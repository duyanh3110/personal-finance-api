from transaction import Transaction


class TransactionManager:
    def __init__(self):
        self.transactions: dict[int, Transaction] = {}

    def add_transaction(self, transaction: Transaction) -> None:
        if transaction.id in self.transactions:
            raise ValueError(f"Transaction with ID {transaction.id} already exists")

        self.transactions[transaction.id] = transaction

    def get_transaction(self, transaction_id: int) -> Transaction:
        self._check_transaction_exist(transaction_id)

        return self.transactions[transaction_id]

    def delete_transaction(self, transaction_id: int) -> None:
        self._check_transaction_exist(transaction_id)

        del self.transactions[transaction_id]

    def get_all_transactions(self) -> list[Transaction]:
        return list(self.transactions.values())

    def get_balance(self) -> float:
        balance = 0

        for transaction in self.transactions.values():
            if transaction.transaction_type == "income":
                balance += transaction.amount
            else:
                balance -= transaction.amount

        return balance

    def _check_transaction_exist(self, transaction_id: int) -> None:
        if transaction_id not in self.transactions:
            raise KeyError(f"Transaction with ID {transaction_id} not found")
