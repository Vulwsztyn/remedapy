from collections.abc import Callable, Sequence
from typing import TYPE_CHECKING, overload

import remedapy as R

from .decorator import make_data_last

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparisonT


@overload
def sorted_last_index(data: Sequence['SupportsRichComparisonT'], item: 'SupportsRichComparisonT', /) -> int: ...


@overload
def sorted_last_index(item: 'SupportsRichComparisonT', /) -> Callable[[Sequence['SupportsRichComparisonT']], int]: ...


@make_data_last
def sorted_last_index(data: Sequence['SupportsRichComparisonT'], item: 'SupportsRichComparisonT', /) -> int:
    return R.sorted_index_with(data, R.le(item))
