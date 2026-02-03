from collections.abc import Callable, Iterable
from typing import TypeAlias, TypeVar, cast, overload

from .decorator import make_data_last

T = TypeVar('T')
NestedList: TypeAlias = Iterable[T | 'NestedList[T]']


@overload
def flat(it: NestedList[T], /) -> Iterable[T]: ...


@overload
def flat() -> Callable[[NestedList[T]], Iterable[T]]: ...


@overload
def flat(it: NestedList[T], /, *, depth: int) -> NestedList[T]: ...


@overload
def flat(*, depth: int) -> Callable[[NestedList[T]], NestedList[T]]: ...


def flat_infinite(it: NestedList[T], /) -> Iterable[T]:
    for i in it:
        if isinstance(i, Iterable):
            i = cast(NestedList[T], i)
            yield from flat_infinite(i)
        else:
            yield i


def flat_with_depth(it: NestedList[T], /, *, depth: int) -> Iterable[T] | NestedList[T]:
    for i in it:
        if isinstance(i, Iterable) and depth > 0:
            i = cast(NestedList[T], i)
            yield from flat_with_depth(i, depth=depth - 1)
        else:
            yield i


@make_data_last
def flat(it: NestedList[T], /, *, depth: int | None = None) -> Iterable[T] | NestedList[T]:
    if depth is None:
        yield from flat_infinite(it)
    else:
        yield from flat_with_depth(it, depth=depth)
