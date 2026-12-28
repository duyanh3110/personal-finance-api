class Transaction:
    def __init__(
        self,
        id: int,
        amount: float,
        transaction_type: str,
        category: str,
        description: str,
        date: str,
    ):
        if id <= 0:
            raise ValueError("ID must be greater than 0")
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
        if transaction_type not in ["income", "expense"]:
            raise ValueError("Type must be income or expense")
        if len(category) == 0:
            raise ValueError("Category must not be empty")

        self.id = id
        self.amount = amount
        self.transaction_type = transaction_type
        self.category = category
        self.description = description
        self.date = date
