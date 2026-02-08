from collections.abc import Callable, Set
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key', int, str)

T = TypeVar('T')


@overload
def is_proper_superset(set1: Set[T], set2: Set[T]) -> bool: ...


@overload
def is_proper_superset(set1: Set[T], /) -> Callable[[Set[T]], bool]: ...


@overload
def is_proper_superset(set1: dict[Key, T], set2: dict[Key, T]) -> bool: ...


@overload
def is_proper_superset(set1: dict[Key, T], /) -> Callable[[dict[Key, T]], bool]: ...


@make_data_last
def is_proper_superset(set1: Set[T] | dict[Key, T], set2: Set[T] | dict[Key, T], /) -> bool:
    if isinstance(set1, dict):
        return set1.items() > set2.items()  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType, reportAttributeAccessIssue]
    return set1 > set2  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType, reportAttributeAccessIssue, reportOperatorIssue]
