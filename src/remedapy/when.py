import inspect
from collections.abc import Callable
from typing import ParamSpec, TypeVar, overload

from remedapy.decorator import make_data_last

# TODO: onFalse

T = TypeVar('T')
R = TypeVar('R')
P = ParamSpec('P')


@overload
def when(
    data: T,
    predicate: Callable[[T], bool] | Callable[[], bool],
    onTrue: Callable[[T], R],
    /,
) -> R | T: ...


@overload
def when(
    predicate: Callable[[T], bool] | Callable[[], bool],
    onTrue: Callable[[T], R],
    /,
) -> Callable[[T], R | T]: ...


@make_data_last
def when(
    data: T,
    predicate: Callable[..., bool],
    onTrue: Callable[[T], R],
    /,
) -> R | T:
    sig = inspect.signature(predicate)
    param_count = len(sig.parameters.values())
    is_true = predicate(data) if param_count > 0 else predicate()  # pyright: ignore[reportCallIssue]
    if is_true:
        return onTrue(data)
    return data
