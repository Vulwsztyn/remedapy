import inspect
from collections.abc import Callable, Iterable, Sequence
from typing import TypeVar, cast, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def partition(data: Iterable[T], predicate: Callable[[T], bool], /) -> tuple[list[T], list[T]]: ...


@overload
def partition(data: Iterable[T], predicate: Callable[[T, int], bool], /) -> tuple[list[T], list[T]]: ...


@overload
def partition(data: Iterable[T], predicate: Callable[[T, int, Sequence[T]], bool], /) -> tuple[list[T], list[T]]: ...


@overload
def partition(predicate: Callable[[T], bool], /) -> Callable[[Iterable[T]], tuple[list[T], list[T]]]: ...


@overload
def partition(predicate: Callable[[T, int], bool], /) -> Callable[[Iterable[T]], tuple[list[T], list[T]]]: ...


@overload
def partition(
    predicate: Callable[[T, int, Sequence[T]], bool],
    /,
) -> Callable[[Iterable[T]], tuple[list[T], list[T]]]: ...


@make_data_last
def partition(
    data: Iterable[T],
    callbackfn: Callable[[T], bool] | Callable[[T, int], bool] | Callable[[T, int, Sequence[T]], bool],
    /,
) -> tuple[list[T], list[T]]:
    sig = inspect.signature(callbackfn)
    num_params = len(sig.parameters)
    result: tuple[list[T], list[T]] = ([], [])
    match num_params:
        case 1:
            callbackfn = cast(Callable[[T], bool], callbackfn)
            for item in data:
                result[0 if callbackfn(item) else 1].append(item)
        case 2:
            callbackfn = cast(Callable[[T, int], bool], callbackfn)
            for index, item in enumerate(data):
                result[0 if callbackfn(item, index) else 1].append(item)
        case 3:
            callbackfn = cast(Callable[[T, int, Sequence[T]], bool], callbackfn)
            data_list = list(data)  # TODO: make conditional and configurable
            for index, item in enumerate(data_list):
                result[0 if callbackfn(item, index, data_list) else 1].append(item)
        case _:  # pragma: no cover
            raise ValueError(f'Unsupported number of parameters: {num_params}')
    return result
