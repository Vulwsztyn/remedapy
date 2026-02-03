from collections import defaultdict
from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
U = TypeVar('U')


@overload
def count_by(data: Iterable[T], fn: Callable[[T], U], /) -> dict[U, int]: ...


@overload
def count_by(fn: Callable[[T], U], /) -> Callable[[Iterable[T]], dict[U, int]]: ...


@make_data_last
def count_by(data: Iterable[T], fn: Callable[[T], U], /) -> dict[U, int]:
    result: defaultdict[U, int] = defaultdict(int)
    for item in data:
        result[fn(item)] += 1
    return dict(result)
