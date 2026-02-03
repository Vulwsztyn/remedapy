from collections.abc import Callable, Iterable, Sequence
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def reverse(it: Sequence[T], /) -> Iterable[T]: ...


@overload
def reverse() -> Callable[[Sequence[T]], Iterable[T]]: ...


@make_data_last
def reverse(it: Sequence[T], /) -> Iterable[T]:
    yield from reversed(it)
