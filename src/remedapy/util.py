from collections.abc import Collection, Iterable, Sequence
from typing import Any, TypeGuard, TypeVar

T = TypeVar('T')


def is_persisted(iterable: Iterable[Any]) -> bool:
    """Return True if iterable supports multiple passes."""
    return isinstance(iterable, Collection) or hasattr(iterable, '__getitem__')


def is_sequence(iterable: Iterable[T]) -> TypeGuard[Sequence[T]]:
    return isinstance(iterable, Sequence)
