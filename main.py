from transaction import Transaction
from transaction_manager import TransactionManager


def main() -> None:
    manager = TransactionManager()

    # Create transactions
    transactions = [
        {
            "id": 1,
            "amount": 3200,
            "transaction_type": "income",
            "category": "salary",
            "description": "monthly salary",
            "date": "31-12-2026",
        },
        {
            "id": 2,
            "amount": 950,
            "transaction_type": "expense",
            "category": "shopping",
            "description": "grocery purchase",
            "date": "30-12-2026",
        },
        {
            "id": 3,
            "amount": -250,
            "transaction_type": "expense",
            "category": "bill",
            "description": "renting house",
            "date": "22-12-2026",
        },
    ]

    # Add transactions
    result = manager.add_transactions(transactions)
    print(result)
    print("Adding processes completed")

    # Get all transactions
    print_transactions(manager.get_all_transactions())

    # Get transaction by ID
    print_transaction(manager.get_transaction(2))

    # Check balance
    print(f"Current balance: {manager.get_balance()}")

    # Delete transaction
    manager.delete_transaction(2)
    print_transactions(manager.get_all_transactions())

    # Check updated balance
    print(f"Current balance: {manager.get_balance()}")


def print_transactions(list_items: list[Transaction]) -> None:
    for item in list_items:
        print(f"ID: {item.id}, Amount: {item.amount}")


def print_transaction(transaction: Transaction) -> None:
    print(f"ID: {transaction.id}")
    print(f"Amount: {transaction.amount}")
    print(f"Category: {transaction.category}")


if __name__ == "__main__":
    main()
