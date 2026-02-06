from collections.abc import Callable, Iterable, Sequence
from typing import TypeVar, overload

from remedapy.decorator import make_data_last
from remedapy.is_sequence import is_sequence

T = TypeVar('T')


@overload
def split_at(data: Iterable[T], at: int, /) -> tuple[Sequence[T], Sequence[T]]: ...


@overload
def split_at(at: int, /) -> Callable[[Iterable[T]], tuple[Sequence[T], Sequence[T]]]: ...


@make_data_last
def split_at(
    data: Iterable[T],
    n: int,
    /,
) -> tuple[Sequence[T], Sequence[T]]:
    if is_sequence(data):
        data_list = data
    else:
        data_list = list(data)
    n_ = n % len(data_list)
    index = 0
    result: tuple[list[T], list[T]] = ([], [])
    for i, v in enumerate(data_list):
        if i == n_:
            index = 1
        result[index].append(v)
    return result
