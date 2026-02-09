from collections.abc import Callable
from typing import ParamSpec, TypeVar, overload

import remedapy as R
from remedapy.decorator import make_data_last

T = TypeVar('T')
ReturnType = TypeVar('ReturnType')
ReturnType2 = TypeVar('ReturnType2')
P = ParamSpec('P')
Predicate = Callable[[T], bool] | Callable[[], bool]
OnTrue = Callable[[T], ReturnType] | Callable[[], ReturnType]


@overload
def when(
    data: T,
    predicate: Predicate[T],
    onTrue: OnTrue[T, ReturnType],
    /,
) -> ReturnType | T: ...


@overload
def when(
    predicate: Predicate[T],
    onTrue: OnTrue[T, ReturnType],
    /,
) -> Callable[[T], ReturnType | T]: ...


@overload
def when(
    data: T,
    predicate: Predicate[T],
    onTrue: OnTrue[T, ReturnType],
    /,
    *,
    on_false: OnTrue[T, ReturnType2],
) -> ReturnType2 | ReturnType | T: ...


@overload
def when(
    predicate: Predicate[T],
    onTrue: OnTrue[T, ReturnType],
    /,
    *,
    on_false: OnTrue[T, ReturnType2],
) -> Callable[[T], ReturnType2 | ReturnType | T]: ...


@make_data_last
def when(
    data: T,
    predicate: Callable[..., bool],
    onTrue: OnTrue[T, ReturnType],
    /,
    *,
    on_false: OnTrue[T, ReturnType] | None = None,
) -> ReturnType | T:
    apply_to_data = R.apply(data)
    is_true = apply_to_data(predicate)
    if is_true:
        return apply_to_data(onTrue)
    if on_false is None:
        return data
    return apply_to_data(on_false)
