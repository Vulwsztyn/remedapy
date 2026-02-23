from collections.abc import Callable, Collection
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key', str, int)
T = TypeVar('T')


@overload
def omit(data: dict[Key, T], /, keys: Collection[Key]) -> dict[Key, T]: ...


@overload
def omit(keys: Collection[Key], /) -> Callable[[dict[Key, T]], dict[Key, T]]: ...


@make_data_last
def omit(data: dict[Key, T], keys: Collection[Key], /) -> dict[Key, T]:
    """
    Creates a new dict by removing the given keys from the given dict.

    Parameters
    ----------
    data: dict[K, V]
        The dict to omit keys from.
    keys: Collection[K]
        The keys to omit from the dict.

    Returns
    -------
    dict[K, V]
        The new dict with the omitted keys.

    See Also
    --------
    omit_by
    pick

    Examples
    --------
    Data first:
    >>> list(R.keys(['x', 'y', 'z']))
    ['0', '1', '2']
    >>> list(R.keys({'a': 'x', 'b': 'y', '5': 'z'}))
    ['a', 'b', '5']

    Data last:
    >>> R.pipe(['x', 'y', 'z'], R.keys(), list)
    ['0', '1', '2']
    >>> R.pipe({'a': 'x', 'b': 'y', '5': 'z'}, R.keys(), list)
    ['a', 'b', '5']

    """
    return {k: v for k, v in data.items() if k not in keys}
