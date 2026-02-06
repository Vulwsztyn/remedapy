from collections.abc import Callable, Iterable
from typing import overload

from remedapy.decorator import make_data_last
from remedapy.identity import identity
from remedapy.mean_by import mean_by


@overload
def mean(data: Iterable[int | float], /) -> float: ...


@overload
def mean() -> Callable[[Iterable[int | float]], float]: ...


@make_data_last
def mean(data: Iterable[int | float], /) -> float:
    return mean_by(data, identity())
