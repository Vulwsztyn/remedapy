from collections.abc import Callable, Iterable, Reversible, Sized
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')
U = TypeVar('U')


@overload
def find_last_index(data: Iterable[T], predicate: Callable[[T], bool], /, default: U = -1) -> int | U: ...


@overload
def find_last_index(predicate: Callable[[T], bool], /, default: U = -1) -> Callable[[Iterable[T]], int | U]: ...


@make_data_last
def find_last_index(iterable: Iterable[T], predicate: Callable[[T], bool], /, default: U = -1) -> int | U:
    """
    Returns the index of the last element of the iterable that satisfies the predicate.

    If no element does returns default provided (default default value is -1).

    Parameters
    ----------
    iterable : Iterable[T]
        Input iterable (positional-only).
    predicate: Callable[[T], bool]
        Predicate to check the elements of the iterable (positional-only).
    default: U
        Default value to return if no element satisfies the predicate - default default value is -1 (keyword-only).

    Returns
    -------
    int | U
        Index of the last element of the iterable that satisfies the predicate or the default value.

    Examples
    --------
    Data first:
    >>> R.find_last_index([1, 3, 4, 6], R.is_even)
    3
    >>> R.find_last_index([1, 3, 4, 6], lambda x: x % 2 == 0)
    3
    >>> R.find_last_index([1, 3, 4, 6], lambda x: 1 < x < 4)
    1
    >>> R.find_last_index([1, 3, 4, 6], lambda x: x > 8)
    -1
    >>> R.find_last_index([1, 3, 4, 6], lambda x: x > 8, default=69)
    69

    Data last:
    >>> R.find_last_index(R.is_even)([1, 3, 4, 6])
    3
    >>> R.pipe([1, 2, 3, 4, 3, 2, 1], R.find_last_index(R.is_even))
    5
    >>> R.pipe([1, 3, 5], R.find_last_index(R.is_even, default=10))
    10

    """
    # TODO
    if isinstance(iterable, Reversible) and isinstance(iterable, Sized):
        i = len(iterable) - 1
        for item in reversed(iterable):
            if predicate(item):
                return i
            i -= 1
        return default
    result: U | int = default
    for i, item in enumerate(iterable):
        if predicate(item):
            result = i
    return result
