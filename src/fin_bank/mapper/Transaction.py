from fin_bank.models.Transaction import Transaction
from fin_bank.models.Deposit import Deposit
from fin_bank.models.Withdraw import Withdraw
from fin_bank.models.Transfer import Transfer

from fin_bank.schemas.Transaction import (
    TransactionCreate,
    DepositTransactionCreate,
    WithdrawTransactionCreate,
    TransferTransactionCreate
)


class TransactionMapper:

    @staticmethod
    def to_model(data: TransactionCreate) -> Transaction:

        transaction = Transaction(
            type=data.type,
            amount=data.amount,
            reason=data.reason
        )

        if isinstance(data, DepositTransactionCreate):
            transaction.deposit = Deposit(
                account_id=data.account_id
            )

        elif isinstance(data, WithdrawTransactionCreate):
            transaction.withdraw = Withdraw(
                account_id=data.account_id
            )

        elif isinstance(data, TransferTransactionCreate):
            transaction.transfer = Transfer(
                source_id=data.source_id,
                sink_id=data.sink_id
            )

        return transaction

    @staticmethod
    def to_read(entity: Transaction):
        from fin_bank.schemas.transaction import TransactionResponse

        return TransactionResponse.model_validate(entity)

    @staticmethod
    def to_read_list(entities: list[Transaction]):
        return [
            TransactionMapper.to_read(entity)
            for entity in entities
        ]