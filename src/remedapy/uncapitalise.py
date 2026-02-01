from collections.abc import Callable
from typing import overload

from remedapy.decorator import make_data_last


@overload
def uncapitalise(s: str, /) -> str: ...


@overload
def uncapitalise() -> Callable[[str], str]: ...


@make_data_last
def uncapitalise(s: str, /) -> str:
    if not s:
        return s
    return f'{s[0].lower()}{s[1:]}'
