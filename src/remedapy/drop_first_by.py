from collections.abc import Callable, Iterable
from typing import TYPE_CHECKING, TypeVar, overload

from .decorator import make_data_last

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparison

T = TypeVar('T')


@overload
def drop_first_by(it: Iterable[T], n: int, fn: Callable[[T], 'SupportsRichComparison'], /) -> Iterable[T]: ...


@overload
def drop_first_by(n: int, fn: Callable[[T], 'SupportsRichComparison'], /) -> Callable[[Iterable[T]], Iterable[T]]: ...


@make_data_last
def drop_first_by(it: Iterable[T], n: int, fn: Callable[[T], 'SupportsRichComparison'], /) -> Iterable[T]:
    for i, x in enumerate(sorted(it, key=fn)):
        if i < n:
            continue
        yield x
