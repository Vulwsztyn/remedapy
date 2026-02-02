import random
import string
from collections.abc import Callable
from typing import overload

from remedapy.decorator import make_data_last


@overload
def random_string(length: int, /) -> str: ...


@overload
def random_string() -> Callable[[int], str]: ...


@make_data_last
def random_string(length: int, /) -> str:
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))
