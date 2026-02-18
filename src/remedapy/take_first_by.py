from collections.abc import Callable, Iterable
from typing import TYPE_CHECKING, TypeVar, overload

from .decorator import make_data_last

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparison

T = TypeVar('T')


@overload
def take_first_by(it: Iterable[T], n: int, fn: Callable[[T], 'SupportsRichComparison'], /) -> Iterable[T]: ...


@overload
def take_first_by(n: int, fn: Callable[[T], 'SupportsRichComparison'], /) -> Callable[[Iterable[T]], Iterable[T]]: ...


@make_data_last
def take_first_by(iterable: Iterable[T], n: int, function: Callable[[T], 'SupportsRichComparison'], /) -> Iterable[T]:
    """
    Yields the first n elements of the iterable, if sorted by the function provided.

    Parameters
    ----------
    iterable : Iterable[T]
        Input iterable (positional-only).
    n : int
        Number of elements to yield (positional-only).
    function: Callable[[T], 'SupportsRichComparison']
        Function to sort the iterable by (positional-only).

    Returns
    -------
    Iterable[T]
        First n elements of the iterable if sorted by the function provided.

    Examples
    --------
    Data first:
    >>> list(R.take_first_by(['aa', 'aaaa', 'a', 'aaa'], 2, R.length))
    ['a', 'aa']

    Data last:
    >>> list(R.pipe(['aa', 'aaaa', 'a', 'aaa'], R.take_first_by(2, R.length)))
    ['a', 'aa']

    """
    # TODO: profile and optimise if accumulating the first n values is faster
    for i, x in enumerate(sorted(iterable, key=function)):
        if i >= n:
            break
        yield x
