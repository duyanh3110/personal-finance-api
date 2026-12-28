# Personal Finance API

A backend application for managing personal financial transactions, tracking income and expenses, and calculating account balances.

The project is being developed incrementally, starting with core domain models and business logic before introducing REST APIs, persistent storage, authentication, and automated testing.

## Features

### Implemented

- Transaction domain model with input validation
- Income and expense management
- In-memory transaction storage
- Duplicate transaction prevention
- Retrieve transactions by ID
- Retrieve all transactions
- Delete transactions
- Calculate account balance

### Planned

- Update and filter transactions
- Category-based financial summaries
- REST API with FastAPI
- PostgreSQL database integration
- Database migrations
- User authentication and authorization
- Unit and integration testing
- Docker containerization
- CI/CD pipeline

## Tech Stack

| Technology | Purpose | Status |
|---|---|---|
| Python | Core application | Implemented |
| Ruff | Linting and formatting | Configured |
| FastAPI | REST API | Planned |
| PostgreSQL | Persistent storage | Planned |
| SQLAlchemy | Database access | Planned |
| Alembic | Database migrations | Planned |
| Pytest | Automated testing | Planned |
| Docker | Containerization | Planned |
| GitHub Actions | CI/CD | Planned |

## Project Structure

```text
personal-finance-api/
├── .vscode/
│   └── settings.json
├── transaction.py
├── transaction_manager.py
├── main.py
├── pyproject.toml
├── .gitignore
└── README.md
```

## Getting Started

### Create a virtual environment

```bash
python3 -m venv .venv
```

### Activate the virtual environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Run the application

```bash
python main.py
```

## Architecture

The current implementation separates the application into two main components:

- **Transaction:** Represents a financial transaction and enforces domain validation rules.
- **TransactionManager:** Manages transaction storage, retrieval, deletion, and balance calculation.

Transactions are stored in a dictionary indexed by transaction ID, providing efficient average-case lookup, insertion, and deletion.

The architecture will evolve as persistent storage and API layers are introduced.

## Engineering Practices

- Separation of concerns
- Type hints
- Explicit input validation
- Meaningful exception handling
- Readable and maintainable code
- Consideration of time and space complexity
- Consistent linting and formatting
- Conventional Commits

## Development Roadmap

- [x] Phase 1 — Core domain model and business logic
- [ ] Phase 2 — Exception handling and automated testing
- [ ] Phase 3 — REST API development
- [ ] Phase 4 — Database integration
- [ ] Phase 5 — Authentication and authorization
- [ ] Phase 6 — Containerization and CI/CD
- [ ] Phase 7 — Deployment and production readiness

## Project Status

Under active development. The current version uses in-memory storage and is not intended for production use.
