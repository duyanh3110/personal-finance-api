from typing import Any

from transaction import Transaction
from transaction_validation_error import TransactionValidationError


class TransactionManager:
    def __init__(self) -> None:
        self.transactions: dict[int, Transaction] = {}

    def add_transaction(self, transaction: Transaction) -> None:
        if transaction.id in self.transactions:
            raise TransactionValidationError(
                "DUPLICATE_ID", f"Transaction with ID {transaction.id} already exists"
            )

        self.transactions[transaction.id] = transaction

    def add_transactions(self, transactions: list[dict[str, Any]]) -> dict:
        errors = []
        created_ids = []

        for raw_data in transactions:
            try:
                transaction = Transaction(**raw_data)
                self.add_transaction(transaction)
                created_ids.append(transaction.id)
            except TransactionValidationError as error:
                errors.append(
                    {
                        "transaction_id": raw_data.get("id"),
                        "code": error.code,
                        "message": error.message,
                    }
                )

        if not errors:
            status = "success"
        elif not created_ids:
            status = "failed"
        else:
            status = "partial_success"

        return {
            "status": status,
            "total": len(transactions),
            "successful": len(created_ids),
            "failed": len(errors),
            "created_ids": created_ids,
            "errors": errors,
        }

    def get_transaction(self, transaction_id: int) -> Transaction:
        self._check_transaction_exist(transaction_id)

        return self.transactions[transaction_id]

    def delete_transaction(self, transaction_id: int) -> None:
        self._check_transaction_exist(transaction_id)

        del self.transactions[transaction_id]

    def get_all_transactions(self) -> list[Transaction]:
        return list(self.transactions.values())

    def get_balance(self) -> float:
        balance = 0.0

        for transaction in self.transactions.values():
            if transaction.transaction_type == "income":
                balance += transaction.amount
            else:
                balance -= transaction.amount

        return balance

    def _check_transaction_exist(self, transaction_id: int) -> None:
        if transaction_id not in self.transactions:
            raise KeyError(f"Transaction with ID {transaction_id} not found")
