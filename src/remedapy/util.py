from collections.abc import Collection, Iterable
from typing import Any, Literal, TypeVar

T = TypeVar('T')
NonNegativeInt = Literal[0, -1, -2, -3, -4, -5, -6, -7, -8, -9, -10]


def is_persisted(iterable: Iterable[Any]) -> bool:
    """Return True if iterable supports multiple passes."""
    return isinstance(iterable, Collection) or hasattr(iterable, '__getitem__')
