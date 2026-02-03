from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')
U = TypeVar('U')

real_zip = zip


@overload
def zip(first: Iterable[T], second: Iterable[U], /) -> Iterable[tuple[T, U]]: ...


@overload
def zip(second: Iterable[U], /) -> Callable[[Iterable[T]], Iterable[tuple[T, U]]]: ...


@make_data_last
def zip(first: Iterable[T], second: Iterable[U], /) -> Iterable[tuple[T, U]]:
    yield from real_zip(first, second, strict=False)
