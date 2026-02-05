from collections.abc import Callable, Iterable
from typing import TYPE_CHECKING, TypeVar, overload

from .decorator import make_data_last

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparison

T = TypeVar('T')


@overload
def nth_by(it: Iterable[T], index: int, fn: Callable[[T], 'SupportsRichComparison'], /) -> T: ...


@overload
def nth_by(index: int, fn: Callable[[T], 'SupportsRichComparison'], /) -> Callable[[Iterable[T]], T]: ...


@make_data_last
def nth_by(it: Iterable[T], index: int, fn: Callable[[T], 'SupportsRichComparison'], /) -> T:
    return sorted(it, key=fn)[index]
