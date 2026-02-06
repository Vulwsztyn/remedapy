from collections.abc import Callable, Iterable
from typing import TYPE_CHECKING, TypeVar, overload

from .decorator import make_data_last

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparison

T = TypeVar('T')


@overload
def first_by(it: Iterable[T], fn: Callable[[T], 'SupportsRichComparison'], /) -> T: ...


@overload
def first_by(fn: Callable[[T], 'SupportsRichComparison'], /) -> Callable[[Iterable[T]], T]: ...


@make_data_last
def first_by(it: Iterable[T], fn: Callable[[T], 'SupportsRichComparison'], /) -> T:
    iterable = iter(it)
    current = next(iterable)
    current_mapped = fn(current)
    for i in iterable:
        i_mapped = fn(i)
        if i_mapped < current_mapped:  # pyright: ignore[reportOperatorIssue]
            current = i
            current_mapped = i_mapped
    return current
