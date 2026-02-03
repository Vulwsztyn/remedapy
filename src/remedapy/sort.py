from collections.abc import Callable, Iterable
from typing import TYPE_CHECKING, TypeVar, overload

from .decorator import make_data_last

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparison

T = TypeVar('T')


@overload
def sort(it: Iterable[T], fn: Callable[[T], 'SupportsRichComparison'], /) -> list[T]: ...


@overload
def sort(fn: Callable[[T], 'SupportsRichComparison'], /) -> Callable[[Iterable[T]], list[T]]: ...


@make_data_last
def sort(it: Iterable[T], fn: Callable[[T], 'SupportsRichComparison'], /) -> list[T]:
    return sorted(it, key=fn)
