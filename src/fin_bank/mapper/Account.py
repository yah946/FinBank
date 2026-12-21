from typing import Sequence
import random
import secrets
from fin_bank.models.Account import Account, AccountStatus
from fin_bank.schemas.Account import AccountCreate, AccountUpdate, AccountResponse



class AccountMapper:

    @staticmethod
    def to_model(data: AccountCreate) -> Account:
        return Account(
            rib=f"{secrets.randbelow(10**12):012d}",
            balance = 0,
            status = AccountStatus.ACTIVE,
            type = data.type,
            client_id = data.client_id
        )

    @staticmethod
    def update_model(account: Account, data: AccountUpdate) -> Account:
        fields = data.model_dump(exclude_unset=True, exclude_none=True)
        for key,value in fields.items():
            setattr(account,key,value)
        return account

    @staticmethod
    def to_read(account: Account) -> AccountResponse:
        return AccountResponse.model_validate(account)

    @staticmethod
    def to_read_list(accounts: Sequence[Account]) -> Sequence[AccountResponse]:
        return [AccountMapper.to_read(account) for account in accounts]