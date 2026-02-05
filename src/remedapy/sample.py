import random
from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def sample(it: Iterable[T], size: int, /) -> list[T]: ...


@overload
def sample(size: int, /) -> Callable[[Iterable[T]], list[T]]: ...


@make_data_last
def sample(it: Iterable[T], size: int, /) -> list[T]:
    return random.sample(list(it), size)
