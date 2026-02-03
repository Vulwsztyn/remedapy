import inspect
from collections.abc import Callable, Iterable, Sequence
from typing import TypeVar, cast, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
R = TypeVar('R')


@overload
def flat_map(data: Iterable[T], callbackfn: Callable[[], Iterable[R]], /) -> Iterable[R]: ...


@overload
def flat_map(data: Iterable[T], callbackfn: Callable[[T], Iterable[R]], /) -> Iterable[R]: ...


@overload
def flat_map(data: Iterable[T], callbackfn: Callable[[T, int], Iterable[R]], /) -> Iterable[R]: ...


@overload
def flat_map(data: Iterable[T], callbackfn: Callable[[T, int, Sequence[T]], Iterable[R]], /) -> Iterable[R]: ...


@overload
def flat_map(
    callbackfn: Callable[[T], Iterable[R]]
    | Callable[[T, int], Iterable[R]]
    | Callable[[T, int, Sequence[T]], Iterable[R]],
    /,
) -> Callable[[Iterable[T]], Iterable[R]]: ...


@make_data_last
def flat_map(
    data: Iterable[T],
    callbackfn: Callable[[], Iterable[R]]
    | Callable[[T], Iterable[R]]
    | Callable[[T, int], Iterable[R]]
    | Callable[[T, int, Sequence[T]], Iterable[R]],
    /,
) -> Iterable[R]:
    sig = inspect.signature(callbackfn)
    num_params = len(sig.parameters)
    match num_params:
        case 0:
            callbackfn = cast(Callable[[], Iterable[R]], callbackfn)
            for _ in data:
                yield from callbackfn()
        case 1:
            callbackfn = cast(Callable[[T], Iterable[R]], callbackfn)
            for x in data:
                yield from callbackfn(x)
        case 2:
            callbackfn = cast(Callable[[T, int], Iterable[R]], callbackfn)
            for i, x in enumerate(data):
                yield from callbackfn(x, i)
        case 3:
            callbackfn = cast(Callable[[T, int, Iterable[T]], Iterable[R]], callbackfn)
            data_list = list(data)
            for i, x in enumerate(data_list):
                yield from callbackfn(x, i, data_list)
        case _:  # pragma: no cover
            raise ValueError(f'Unsupported number of parameters: {num_params}')
