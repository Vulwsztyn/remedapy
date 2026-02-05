from collections.abc import Callable, Iterable
from typing import TYPE_CHECKING, overload

from .decorator import make_data_last

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparisonT


@overload
def sorted_last_index(data: Iterable['SupportsRichComparisonT'], item: 'SupportsRichComparisonT', /) -> int: ...


@overload
def sorted_last_index(item: 'SupportsRichComparisonT', /) -> Callable[[Iterable['SupportsRichComparisonT']], int]: ...


@make_data_last
def sorted_last_index(data: Iterable['SupportsRichComparisonT'], item: 'SupportsRichComparisonT', /) -> int:
    # TODO: use bisect
    s = sorted(data)
    for i, v in enumerate(s):
        if v > item:  # pyright: ignore[reportOperatorIssue]
            return i
    return len(s)
