import inspect
from collections.abc import Callable, Iterable, Sequence
from typing import TypeVar, cast, overload

T = TypeVar('T')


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


def filter(
    data: Iterable[T] | Callable[[T], bool] | Callable[[T, int], bool] | Callable[[T, int, Sequence[T]], bool],
    callbackfn: Callable[[T], bool] | Callable[[T, int], bool] | Callable[[T, int, Sequence[T]], bool] | None = None,
    /,
) -> Iterable[T] | Callable[[Iterable[T]], Iterable[T]] | Callable[[Sequence[T]], Iterable[T]]:
    if callbackfn is None:
        callbackfn = cast(Callable[[T], bool], data)

        def inner(data: Iterable[T], /) -> Iterable[T]:
            return filter(data, callbackfn)

        return inner
    data = cast(list[T], data)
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
            # from collections.abc import Iterator

            # def can_reiterate(iterable):
            #     """Return True if iterable supports multiple passes."""
            #     return isinstance(iterable, Collection) or hasattr(iterable, '__getitem__')

            return (item for index, item in enumerate(data_list) if callbackfn(item, index, data_list))
        case _:  # pragma: no cover
            raise ValueError(f'Unsupported number of parameters: {num_params}')
