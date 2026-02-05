import random
from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def shuffle(it: Iterable[T], /) -> list[T]: ...


@overload
def shuffle() -> Callable[[Iterable[T]], list[T]]: ...


@make_data_last
def shuffle(it: Iterable[T], /) -> list[T]:
    it = list(it)
    random.shuffle(it)
    return it
