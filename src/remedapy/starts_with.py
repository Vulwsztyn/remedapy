from collections.abc import Callable
from typing import overload

from remedapy.decorator import make_data_last


@overload
def starts_with(data: str, prefix: str, /) -> bool: ...


@overload
def starts_with(prefix: str, /) -> Callable[[str], bool]: ...


@make_data_last
def starts_with(data: str, prefix: str, /) -> bool:
    return data.startswith(prefix)
