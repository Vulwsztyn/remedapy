from collections.abc import Callable
from typing import ParamSpec, TypeVar, overload

import remedapy as R
from remedapy.decorator import make_data_last

# TODO: onFalse

T = TypeVar('T')
ReturnType = TypeVar('ReturnType')
P = ParamSpec('P')


@overload
def when(
    data: T,
    predicate: Callable[[T], bool] | Callable[[], bool],
    onTrue: Callable[[T], ReturnType] | Callable[[], ReturnType],
    /,
) -> ReturnType | T: ...


@overload
def when(
    predicate: Callable[[T], bool] | Callable[[], bool],
    onTrue: Callable[[T], ReturnType] | Callable[[], ReturnType],
    /,
) -> Callable[[T], ReturnType | T]: ...


@make_data_last
def when(
    data: T,
    predicate: Callable[..., bool],
    onTrue: Callable[[T], ReturnType] | Callable[[], ReturnType],
    /,
) -> ReturnType | T:
    apply_to_data = R.apply(data)
    is_true = apply_to_data(predicate)
    if is_true:
        return apply_to_data(onTrue)
    return data
