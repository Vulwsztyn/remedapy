from collections.abc import Callable, Set
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def is_proper_superset(set1: Set[T], set2: Set[T]) -> bool: ...


@overload
def is_proper_superset(set1: Set[T], /) -> Callable[[Set[T]], bool]: ...


@make_data_last
def is_proper_superset(set1: Set[T], set2: Set[T], /) -> bool:
    return set1 > set2
