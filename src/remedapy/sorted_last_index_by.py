from collections.abc import Callable, Sequence
from typing import TYPE_CHECKING, TypeVar, overload

import remedapy as R

from .decorator import make_data_last

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparison

T = TypeVar('T')


@overload
def sorted_last_index_by(data: Sequence['T'], item: 'T', fn: Callable[['T'], 'SupportsRichComparison'], /) -> int: ...


@overload
def sorted_last_index_by(
    item: 'T',
    fn: Callable[['T'], 'SupportsRichComparison'],
    /,
) -> Callable[[Sequence['T']], int]: ...


@make_data_last
def sorted_last_index_by(data: Sequence['T'], item: 'T', fn: Callable[['T'], 'SupportsRichComparison'], /) -> int:
    return R.sorted_index_with(data, R.piped(fn, R.le(fn(item))))
