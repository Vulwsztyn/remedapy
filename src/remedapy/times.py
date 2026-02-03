import inspect
from collections.abc import Callable, Iterable
from typing import TypeVar, cast, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def times(count: int, fn: Callable[[], T], /) -> Iterable[T]: ...


@overload
def times(count: int, fn: Callable[[int], T], /) -> Iterable[T]: ...


@overload
def times(fn: Callable[[], T], /) -> Callable[[int], Iterable[T]]: ...


@overload
def times(fn: Callable[[int], T], /) -> Callable[[int], Iterable[T]]: ...


@make_data_last
def times(count: int, fn: Callable[[], T] | Callable[[int], T], /) -> Iterable[T]:
    sig = inspect.signature(fn)
    num_params = len(sig.parameters)
    match num_params:
        case 0:
            fn = cast(Callable[[], T], fn)
            for _ in range(count):
                yield fn()
        case 1:
            fn = cast(Callable[[int], T], fn)
            for i in range(count):
                yield fn(i)
        case _:  # pragma: no cover
            raise ValueError(f'Unsupported number of parameters: {num_params}')
