# FinBank

FinBank est un système de gestion bancaire digitale exposé via une API REST.  
Le projet vise à gérer des comptes bancaires (courant et épargne), des utilisateurs avec rôles, et des opérations financières sécurisées, avec des règles métier strictes et une traçabilité des actions sensibles.

> Statut : projet en cours d'initialisation (squelette du dépôt). Les fonctionnalités décrites ci-dessous correspondent au périmètre cible.

## Objectifs

- Gérer deux types de comptes bancaires : **courant** et **épargne**, chacun avec ses propres règles.
- Garantir l'**atomicité** des opérations financières (aucune modification partielle en cas d'échec).
- Permettre la **recherche**, le **filtrage**, le **tri** et la **pagination** sur les listes importantes.
- Fournir une API REST documentée (Swagger/OpenAPI) avec une architecture modulaire et maintenable.
- Assurer la traçabilité via des logs techniques et un journal d'audit.

## Périmètre fonctionnel

### Client
- Consulter ses comptes et ses soldes.
- Effectuer des dépôts, des retraits (dans le respect des plafonds) et des virements entre ses comptes courant et épargne.
- Consulter, filtrer et paginer ses transactions (type, période, montant).
- Recevoir une erreur explicite en cas de refus d'opération.

### Gestionnaire
- Consulter les clients qui lui sont affectés et modifier leurs informations.
- Créer un compte courant ou épargne pour un client affecté.
- Bloquer ou débloquer un compte.
- Consulter les comptes et transactions de ses clients (avec filtres et pagination).
- Rechercher un client ou un compte par mot-clé (nom, email, numéro de compte).

### Administrateur
- Créer des clients et des gestionnaires.
- Affecter ou réaffecter un client à un gestionnaire.
- Consulter tous les utilisateurs, comptes et transactions.
- Bloquer ou débloquer un utilisateur.
- Rechercher, filtrer et paginer les utilisateurs/comptes.

## Règles métier

### Utilisateurs et rôles
- Rôles : `CLIENT`, `GESTIONNAIRE`, `ADMIN`.
- Un utilisateur possède un seul rôle.
- L'email est unique.
- Un client a un seul gestionnaire (non bloqué) ; un gestionnaire peut avoir plusieurs clients.
- Un utilisateur bloqué ne peut effectuer aucune action.
- Le blocage conserve l'historique.

### Comptes
- Seuls les clients possèdent des comptes.
- Un client peut avoir au maximum **1 compte courant** et **1 compte épargne**.
- Le numéro de compte est unique et généré automatiquement.
- Le solde initial est à zéro.
- Le propriétaire et le type de compte ne sont pas modifiables.
- Un compte bloqué ne peut ni effectuer ni recevoir d'opération.

### Types de comptes (règles centralisées dans le code, aucun découvert)

| Type | Retrait max / opération | Retrait max / jour |
|---|---:|---:|
| Courant | 2 000 MAD | 5 000 MAD |
| Épargne | 500 MAD | 1 000 MAD |

- Seuls les **retraits** sont comptabilisés dans le cumul journalier.

### Transactions
- Montant strictement positif.
- Le solde ne devient jamais négatif.
- Le solde ne change que via une opération financière.
- Virement autorisé uniquement entre deux comptes **actifs**, **distincts**, appartenant au **même client**.
- Un virement est visible dans l'historique des deux comptes.
- Les opérations financières sont **atomiques** (transaction SQLAlchemy avec rollback en cas d'échec).
- Les transactions ne sont ni modifiables ni supprimables.

## Architecture

Le projet suit une architecture **monolithe modulaire par fonctionnalité**.

Flux de traitement :

```text
Router → Service (contrat abstrait) → ServiceImpl → Repository → Base de données
```

Principes :
- Contrats de services définis via des classes abstraites (`ABC`).
- Injection de dépendances avec `Depends()` (session, repositories, services créés par requête).
- Communication entre modules via les **services** uniquement (jamais via les repositories d'un autre module).
- Mapping explicite modèle SQLAlchemy → schéma Pydantic dans `mapper.py`.
- Montants financiers gérés avec `Decimal`.
- Schéma de base de données versionné avec **Alembic** (migrations dans Git, URL lue depuis `.env`).

### Structure attendue d'un module

```text
module/
├── models.py        # Modèles SQLAlchemy
├── schemas.py       # Schémas Pydantic (entrée/sortie)
├── mapper.py        # Mapping explicite ORM -> schéma
├── repository.py    # Accès aux données
├── service.py       # Contrat abstrait (ABC)
├── service_impl.py  # Implémentation métier
├── exceptions.py    # Exceptions du module
├── dependencies.py  # Dépendances FastAPI (DI)
└── router.py        # Endpoints API
```

### Module `core` (transverse)
- Configuration (`pydantic-settings`, `.env`)
- Connexion base de données / session SQLAlchemy
- Exceptions communes (`DBMSException`) et handlers globaux
- Logging technique
- Utilitaires partagés (pagination, filtrage, tri, etc.)

## Modèle métier (cible)

- **Role** : `id`, `nom` (`CLIENT`, `GESTIONNAIRE`, `ADMIN`)
- **User** : `id`, `nom`, `prenom`, `email`, `statut` (`ACTIF`, `BLOQUE`), `id_role`
- **Affectation** : `id`, `id_client`, `id_gestionnaire`, `date_affectation`
- **Compte** : `id`, `numero_compte`, `solde`, `type_compte` (`COURANT`, `EPARGNE`), `statut` (`ACTIF`, `BLOQUE`), `date_ouverture`, `id_user`
- **Transaction** : `id`, `type` (`DEPOT`, `RETRAIT`, `VIREMENT`), `montant`, `date`, `motif`
- **Depot** : `id_transaction`, `id_compte`
- **Retrait** : `id_transaction`, `id_compte`
- **Virement** : `id_transaction`, `id_compte_source`, `id_compte_destination`
- **AuditLog** : `id`, `id_user`, `action`, `entite`, `id_entite`, `details`, `date`

## Stack technique

- **Langage** : Python (version définie dans `pyproject.toml`)
- **API** : FastAPI
- **Validation / schémas** : Pydantic 2
- **ORM** : SQLAlchemy 2
- **Base de données** : PostgreSQL
- **Migrations** : Alembic
- **Gestion des dépendances** : uv
- **Configuration** : pydantic-settings (`.env`)
- **Logs** : module standard `logging`
- **Documentation API** : Swagger / OpenAPI (généré par FastAPI, `/docs`)

## Structure du dépôt (actuelle)

```text
fin_bank/
├── pyproject.toml
├── README.md
├── .python-version
├── .gitignore
└── src/
    └── fin_bank/
        └── __init__.py
```

La structure sera étendue progressivement selon l'architecture modulaire (modules métier + `core`).

## Prérequis

- Python (compatible avec la contrainte du projet)
- [uv](https://docs.astral.sh/uv/)
- PostgreSQL

## Installation

```bash
# Cloner le dépôt
git clone https://github.com/yah946/FinBank.git
cd fin_bank

# Installer les dépendances
uv sync
```

## Configuration

Créer un fichier `.env` à la racine du projet (non versionné) avec les variables nécessaires, par exemple :

```env
# Base de données
DATABASE_URL=postgresql+psycopg://user:password@localhost:5432/fin_bank

# Application
APP_NAME=FinBank
APP_ENV=development
DEBUG=true
LOG_LEVEL=INFO
```

> Les noms exacts des variables pourront évoluer selon l'implémentation du module `core/config`.

## Lancement (prévu)

Une fois l'application FastAPI en place :

```bash
uv run uvicorn fin_bank.main:app --reload
```

- API : `http://localhost:8000`
- Swagger UI : `http://localhost:8000/docs`
- OpenAPI JSON : `http://localhost:8000/openapi.json`

## Migrations (Alembic)

Les migrations seront versionnées dans le dépôt. Commandes typiques :

```bash
# Générer une migration
uv run alembic revision --autogenerate -m "message"

# Appliquer les migrations
uv run alembic upgrade head

# Revenir en arrière (si nécessaire)
uv run alembic downgrade -1
```

## Gestion des erreurs

- Exception racine : `DBMSException`.
- Exceptions spécifiques par module (hiérarchie cohérente).
- Handlers globaux FastAPI pour convertir les exceptions en réponses HTTP standardisées.
- Codes HTTP adaptés aux cas métier/techniques.
- Les erreurs techniques sont loguées sans exposer de détails sensibles au client.

Format de réponse d'erreur (cible) :

```json
{
  "error": {
    "code": "CODE_ERREUR",
    "message": "Message explicite",
    "details": null
  }
}
```

## Journal d'audit

Un `AuditLog` enregistre automatiquement les actions sensibles :
- création / modification d'utilisateur ;
- affectation / réaffectation client-gestionnaire ;
- création de compte ;
- blocage / déblocage d'utilisateur ;
- blocage / déblocage de compte.

Chaque entrée contient : utilisateur auteur, action, entité ciblée, identifiant, détails, date.

## Qualité et conventions

- Programmation orientée objet et contrats de service explicites (ABC).
- Validation des entrées/sorties avec Pydantic 2.
- `Decimal` pour tous les montants financiers.
- Opérations financières atomiques (rollback en cas d'erreur).
- Pas de modification/suppression des transactions.
- Logs techniques pour le diagnostic, sans fuite d'informations sensibles.

## Suivi

- Gestion des tâches : Jira (projet FIN / FinBank).
- Contrôle de version : Git / GitHub.
