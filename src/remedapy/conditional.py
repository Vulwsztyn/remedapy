from collections.abc import Callable
from typing import ParamSpec, TypeVar, cast, overload

import remedapy as R
from remedapy.decorator import make_data_last

T = TypeVar('T')
ReturnType = TypeVar('ReturnType')
P = ParamSpec('P')
Z = TypeVar('Z')

Predicate = Callable[[T], bool] | Callable[[], bool]
OnTrue = Callable[[T], ReturnType] | Callable[[], ReturnType]
Conditions = list[tuple[Predicate[T], OnTrue[T, ReturnType]] | OnTrue[T, ReturnType]]


@overload
def conditional(
    data: T,
    conditions: Conditions[T, ReturnType],
    /,
) -> ReturnType: ...


@overload
def conditional(
    conditions: Conditions[T, ReturnType],
    /,
) -> Callable[[T], ReturnType]: ...


@make_data_last
def conditional(
    data: T,
    conditions: Conditions[T, ReturnType],
    /,
) -> ReturnType:
    apply_to_data = R.apply(data)
    for condition in conditions:
        if not isinstance(condition, tuple):
            return apply_to_data(condition)
        predicate = cast(Predicate[T], condition[0])
        onTrue = cast(OnTrue[T, ReturnType], condition[1])
        is_true = apply_to_data(predicate)
        if is_true:
            return apply_to_data(onTrue)
    raise ValueError('No condition matched')  # pragma: no cover
