import inspect
from collections.abc import Callable
from typing import Any, Concatenate, ParamSpec, TypeVar

DataT = TypeVar('DataT')
P = ParamSpec('P')
R = TypeVar('R')


def make_data_last(
    f: Callable[Concatenate[DataT, P], R],
) -> Callable[Concatenate[DataT, P], R] | Callable[P, Callable[[DataT], R]]:
    number_of_positional_params = sum(
        1 for x in inspect.signature(f).parameters.values() if x.kind == inspect.Parameter.POSITIONAL_ONLY
    )

    def inner(*args: Any, **kwargs: Any) -> R | Callable[[DataT], R]:
        if len(args) == number_of_positional_params:
            return f(*args, **kwargs)
        return lambda data: f(data, *args, **kwargs)

    return inner  # pyright: ignore[reportReturnType]
