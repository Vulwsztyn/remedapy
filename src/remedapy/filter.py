import inspect
from collections.abc import Callable, Iterable, Sequence
from typing import TypeGuard, TypeVar, cast, overload

from typing_extensions import TypeIs

from remedapy.decorator import make_data_last

T = TypeVar('T')
U = TypeVar('U')


# TypeIs overloads:
@overload
def filter(data: Iterable[T], predicate: Callable[[T], TypeIs[U]], /) -> Iterable[U]: ...


@overload
def filter(data: Iterable[T], predicate: Callable[[T, int], TypeIs[U]], /) -> Iterable[U]: ...


@overload
def filter(data: Iterable[T], predicate: Callable[[T, int, Sequence[T]], TypeIs[U]], /) -> Iterable[U]: ...


@overload
def filter(predicate: Callable[[T], TypeIs[U]], /) -> Callable[[Iterable[T]], Iterable[U]]: ...


@overload
def filter(predicate: Callable[[T, int], TypeIs[U]], /) -> Callable[[Iterable[T]], Iterable[U]]: ...


@overload
def filter(predicate: Callable[[T, int, Sequence[T]], TypeIs[U]], /) -> Callable[[Iterable[T]], Iterable[U]]: ...
# End of TypeIs overloads.
# TypeGuard overloads:
@overload
def filter(data: Iterable[T], predicate: Callable[[T], TypeGuard[U]], /) -> Iterable[U]: ...


@overload
def filter(data: Iterable[T], predicate: Callable[[T, int], TypeGuard[U]], /) -> Iterable[U]: ...


@overload
def filter(data: Iterable[T], predicate: Callable[[T, int, Sequence[T]], TypeGuard[U]], /) -> Iterable[U]: ...


@overload
def filter(predicate: Callable[[T], TypeGuard[U]], /) -> Callable[[Iterable[T]], Iterable[U]]: ...


@overload
def filter(predicate: Callable[[T, int], TypeGuard[U]], /) -> Callable[[Iterable[T]], Iterable[U]]: ...


@overload
def filter(predicate: Callable[[T, int, Sequence[T]], TypeGuard[U]], /) -> Callable[[Iterable[T]], Iterable[U]]: ...
# End of TypeGuard overloads.
@overload
def filter(data: Iterable[T], predicate: Callable[[T], bool], /) -> Iterable[T]: ...


@overload
def filter(data: Iterable[T], predicate: Callable[[T, int], bool], /) -> Iterable[T]: ...


@overload
def filter(data: Iterable[T], predicate: Callable[[T, int, Sequence[T]], bool], /) -> Iterable[T]: ...


@overload
def filter(predicate: Callable[[T], bool], /) -> Callable[[Iterable[T]], Iterable[T]]: ...


@overload
def filter(predicate: Callable[[T, int], bool], /) -> Callable[[Iterable[T]], Iterable[T]]: ...


@overload
def filter(predicate: Callable[[T, int, Sequence[T]], bool], /) -> Callable[[Iterable[T]], Iterable[T]]: ...


@make_data_last
def filter(
    data: Iterable[T],
    callbackfn: Callable[[T], bool] | Callable[[T, int], bool] | Callable[[T, int, Sequence[T]], bool],
    /,
) -> Iterable[T]:
    sig = inspect.signature(callbackfn)
    num_params = len(sig.parameters)
    match num_params:
        case 1:
            callbackfn = cast(Callable[[T], bool], callbackfn)
            return (item for item in data if callbackfn(item))
        case 2:
            callbackfn = cast(Callable[[T, int], bool], callbackfn)
            return (item for index, item in enumerate(data) if callbackfn(item, index))
        case 3:
            callbackfn = cast(Callable[[T, int, Sequence[T]], bool], callbackfn)
            data_list = list(data)  # TODO: make conditional and configurable

            return (item for index, item in enumerate(data_list) if callbackfn(item, index, data_list))
        case _:  # pragma: no cover
            raise ValueError(f'Unsupported number of parameters: {num_params}')
