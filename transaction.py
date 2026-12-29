from transaction_validation_error import TransactionValidationError


class Transaction:
    def __init__(
        self,
        id: int,
        amount: float,
        transaction_type: str,
        category: str,
        description: str,
        date: str,
    ) -> None:
        if id <= 0:
            raise TransactionValidationError("INVALID_ID", "ID must be greater than 0")
        if amount <= 0:
            raise TransactionValidationError(
                "INVALID_AMOUNT", "Amount must be greater than 0"
            )
        if transaction_type not in ["income", "expense"]:
            raise TransactionValidationError(
                "INVALID_TRANSACTION_TYPE", "Type must be income or expense"
            )
        if not category.strip():
            raise TransactionValidationError(
                "INVALID_CATEGORY", "Category must not be empty"
            )

        self.id = id
        self.amount = amount
        self.transaction_type = transaction_type
        self.category = category
        self.description = description
        self.date = date
