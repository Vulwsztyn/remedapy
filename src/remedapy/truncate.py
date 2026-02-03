from collections.abc import Callable
from typing import overload

from remedapy import find_last_index
from remedapy.decorator import make_data_last


@overload
def truncate(s: str, n: int, /, *, omission: str = '...', separator: str = '') -> str: ...


@overload
def truncate(n: int, /, *, omission: str = '...', separator: str = '') -> Callable[[str], str]: ...


@make_data_last
def truncate(s: str, n: int, /, *, omission: str = '...', separator: str = '') -> str:
    if len(s) <= n:
        return s
    cutoff_index = n - len(omission)
    shortened = s[:cutoff_index]
    if not separator or s[cutoff_index] == separator:
        return shortened + omission
    index = find_last_index(shortened, lambda x: x == separator)
    if index > 0:
        return shortened[:index] + omission
    return shortened + omission
