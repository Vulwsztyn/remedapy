from collections.abc import Callable, Iterable
from typing import TYPE_CHECKING, TypeVar, overload

from .decorator import make_data_last

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparison

T = TypeVar('T')


@overload
def sorted_last_index_by(data: Iterable['T'], item: 'T', fn: Callable[['T'], 'SupportsRichComparison'], /) -> int: ...


@overload
def sorted_last_index_by(
    item: 'T',
    fn: Callable[['T'], 'SupportsRichComparison'],
    /,
) -> Callable[[Iterable['T']], int]: ...


@make_data_last
def sorted_last_index_by(data: Iterable['T'], item: 'T', fn: Callable[['T'], 'SupportsRichComparison'], /) -> int:
    # TODO: use bisect
    s = sorted(data, key=fn)
    mapped_item = fn(item)
    for i, v in enumerate(s):
        if fn(v) > mapped_item:  # pyright: ignore[reportOperatorIssue]
            return i
    return len(s)
