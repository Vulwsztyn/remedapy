from collections.abc import Callable
from typing import overload

from remedapy.decorator import make_data_last


@overload
def to_lower_case(s: str, /) -> str: ...


@overload
def to_lower_case() -> Callable[[str], str]: ...


@make_data_last
def to_lower_case(s: str, /) -> str:
    return s.lower()
