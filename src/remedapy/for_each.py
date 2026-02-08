import inspect
from collections.abc import Callable, Iterable
from typing import TypeVar, cast, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def for_each(count: Iterable[T], fn: Callable[[], None], /) -> list[T]: ...


# TODO: check why typing passes?
# fix typing
@overload
def for_each(count: Iterable[T], fn: Callable[[T], T], /) -> list[T]: ...


@overload
def for_each(fn: Callable[[], T], /) -> Callable[[Iterable[T]], list[T]]: ...


@overload
def for_each(fn: Callable[[T], None], /) -> Callable[[Iterable[T]], list[T]]: ...


# TODO: index and whole array?
@make_data_last
def for_each(iterable: Iterable[T], fn: Callable[[], None] | Callable[[T], None], /) -> list[T]:
    sig = inspect.signature(fn)
    num_params = len(sig.parameters)
    result: list[T] = []
    match num_params:
        case 0:
            fn = cast(Callable[[], None], fn)
            for i in iterable:
                fn()
                result.append(i)
        case 1:
            fn = cast(Callable[[T], None], fn)
            for i in iterable:
                fn(i)
                result.append(i)
        case _:  # pragma: no cover
            raise ValueError(f'Unsupported number of parameters: {num_params}')
    return result
