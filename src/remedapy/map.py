import inspect
from collections.abc import Callable, Iterable, Sequence
from typing import TypeVar, cast, overload

T = TypeVar('T')
R = TypeVar('R')


@overload
def map(data: Iterable[T], callbackfn: Callable[[T], R], /) -> Iterable[R]: ...


@overload
def map(data: Iterable[T], callbackfn: Callable[[T, int], R], /) -> Iterable[R]: ...


@overload
def map(data: Iterable[T], callbackfn: Callable[[T, int, Sequence[T]], R], /) -> Iterable[R]: ...


@overload
def map(callbackfn: Callable[[T], R], /) -> Callable[[Iterable[T]], Iterable[R]]: ...


@overload
def map(callbackfn: Callable[[T, int], R], /) -> Callable[[Iterable[T]], Iterable[R]]: ...


@overload
def map(callbackfn: Callable[[T, int, Sequence[T]], R], /) -> Callable[[Iterable[T]], Iterable[R]]: ...


def map(
    data: Iterable[T] | Callable[[T], R] | Callable[[T, int], R] | Callable[[T, int, Sequence[T]], R],
    callbackfn: Callable[[T], R] | Callable[[T, int], R] | Callable[[T, int, Sequence[T]], R] | None = None,
    /,
) -> Iterable[R] | Callable[[Iterable[T]], Iterable[R]]:
    if callbackfn is None:
        callbackfn = cast(Callable[[T], R], data)

        def inner(data: Iterable[T], /) -> Iterable[R]:
            return map(data, callbackfn)

        return inner
    data = cast(list[T], data)
    sig = inspect.signature(callbackfn)
    num_params = len(sig.parameters)
    match num_params:
        case 1:
            callbackfn = cast(Callable[[T], R], callbackfn)
            return (callbackfn(item) for item in data)
        case 2:
            callbackfn = cast(Callable[[T, int], R], callbackfn)
            return (callbackfn(item, index) for index, item in enumerate(data))
        case 3:
            callbackfn = cast(Callable[[T, int, Iterable[T]], R], callbackfn)
            data_list = list(data)
            return (callbackfn(item, index, data_list) for index, item in enumerate(data_list))
        case _:  # pragma: no cover
            raise ValueError(f'Unsupported number of parameters: {num_params}')
