from collections.abc import Callable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def is_even(it: int, /) -> bool: ...


@overload
def is_even() -> Callable[[int], bool]: ...


@make_data_last
def is_even(it: int, /) -> bool:
    return it % 2 == 0
