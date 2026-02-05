from collections.abc import Callable, Iterable
from typing import TYPE_CHECKING, TypeVar, overload

from .decorator import make_data_last

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparisonT


T = TypeVar('T')


@overload
def rank_by(
    data: Iterable['T'],
    item: 'SupportsRichComparisonT',
    fn: Callable[['T'], 'SupportsRichComparisonT'],
    /,
) -> int: ...


@overload
def rank_by(
    item: 'SupportsRichComparisonT',
    fn: Callable[['T'], 'SupportsRichComparisonT'],
    /,
) -> Callable[[Iterable['T']], int]: ...


@make_data_last
def rank_by(
    data: Iterable['T'],
    item: 'SupportsRichComparisonT',
    fn: Callable[['T'], 'SupportsRichComparisonT'],
    /,
) -> int:
    return sum(1 for x in data if fn(x) <= item)  # pyright: ignore[reportOperatorIssue]
