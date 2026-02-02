from collections.abc import Callable
from typing import overload

from remedapy.decorator import make_data_last


@overload
def ends_with(data: str, prefix: str, /) -> bool: ...


@overload
def ends_with(prefix: str, /) -> Callable[[str], bool]: ...


@make_data_last
def ends_with(data: str, prefix: str, /) -> bool:
    return data.endswith(prefix)
