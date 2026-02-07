from collections.abc import Callable
from typing import overload

from remedapy.decorator import make_data_last
from remedapy.to_words import to_words


@overload
def to_kebab_case(s: str, /) -> str: ...


@overload
def to_kebab_case() -> Callable[[str], str]: ...


@make_data_last
def to_kebab_case(s: str, /) -> str:
    return '-'.join(to_words(s)).lower()
