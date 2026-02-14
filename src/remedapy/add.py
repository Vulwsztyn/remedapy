from collections.abc import Callable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last

TNum = TypeVar('TNum', int, float)


@overload
def add(addend: int, /) -> Callable[[TNum], TNum]: ...


@overload
def add(addend: float, /) -> Callable[[int | float], float]: ...


@overload
def add(addend: str, /) -> Callable[[str], str]: ...


@overload
def add(value: int, addend: TNum, /) -> TNum: ...


@overload
def add(value: TNum, addend: int, /) -> TNum: ...


@overload
def add(value: str, addend: str, /) -> str: ...


@make_data_last
def add(
    a: Any,
    b: Any,
    /,
) -> Any:
    """Add two numbers.

    Parameters
    ----------
    a : float
        First number.
    b : float
        Second number.

    Returns
    -------
    float
        Sum of a and b.

    Examples
    --------
    >>> R.add(2, 3)
    5
    >>> R.add(-1, 1)
    0
    >>> R.add(0.1, 0.2) # doctest: +ELLIPSIS
    0.3...

    """
    return a + b
