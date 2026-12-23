from fastapi import FastAPI
from fin_bank.routers import role, user, account, assignment, transaction, auth

app = FastAPI(
    title="Fin Bank API",
    description="Banking management system",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

@app.get("/")
def home():
    return {"message": "Welcome to Fin Bank!"}


app.include_router(auth.router)
app.include_router(role.router)
app.include_router(user.router)
app.include_router(account.router)
app.include_router(assignment.router)
app.include_router(transaction.router)