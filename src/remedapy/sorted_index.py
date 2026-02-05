from collections.abc import Callable, Sequence
from typing import TYPE_CHECKING, overload

from .decorator import make_data_last

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparisonT


@overload
def sorted_index(data: Sequence['SupportsRichComparisonT'], item: 'SupportsRichComparisonT', /) -> int: ...


@overload
def sorted_index(item: 'SupportsRichComparisonT', /) -> Callable[[Sequence['SupportsRichComparisonT']], int]: ...


@make_data_last
def sorted_index(data: Sequence['SupportsRichComparisonT'], item: 'SupportsRichComparisonT', /) -> int:
    # TODO: use bisect
    for i, v in enumerate(data):
        if v >= item:  # pyright: ignore[reportOperatorIssue]
            return i
    return len(data)
