# Papilio SQLAlchemy architecture

Build typed repositories on asynchronous sessions. Use native SQL expressions, dialect-specific bulk operations, transactions and optional Alembic migrations.

## Usage boundary

Use Mapped annotations to type character columns. Configure commit_on_success per session factory or call commit and rollback explicitly.

## Package boundary

The repository builds `papilio_sqlalchemy` from the directory of the same name at the repository root. Start at [the public API](papilio_sqlalchemy/__init__.py).

The package groups its public code under `dialects`, `dishka`, `engine`, `migrations`, `orm`, `repos`, `transactions`.

## Family dependencies

```mermaid
graph LR
    papilio-sqlalchemy --> papilio-sql

```

## Import migration

This project owns the `sqlalchemy` functionality extracted from `papilio-db`. Import it through `papilio_sqlalchemy`. [See usage](docs/README.md).
