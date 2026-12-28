from collections.abc import Generator
from typing import cast

from papilio_sql.discovery import DiscoverySource, discover_modules

from ._native import Mapper, inspect, schema


def _discover_mappers(*sources: DiscoverySource) -> Generator[Mapper[object]]:
    for module in discover_modules(*sources):
        for candidate in vars(module).values():
            if isinstance(candidate, type) and candidate.__module__ == module.__name__:
                inspected: object = inspect(candidate, raiseerr=False)
                if isinstance(inspected, Mapper):
                    mapper = cast(Mapper[object], inspected)
                    if mapper.class_ is candidate:
                        yield mapper


def discover_models(*sources: DiscoverySource) -> tuple[type[object], ...]:
    """Find mapped SQLAlchemy classes declared in the selected sources."""
    unique = dict.fromkeys((mapper.class_ for mapper in _discover_mappers(*sources)))
    return tuple(unique)


def discover_metadata(*sources: DiscoverySource) -> tuple[schema.MetaData, ...]:
    """Return the distinct native metadata collections of discovered models."""
    unique = dict.fromkeys(
        (
            table.metadata
            for mapper in _discover_mappers(*sources)
            for table in mapper.tables
            if isinstance(table, schema.Table)
        )
    )
    return tuple(unique)
