from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key', str, int)
T = TypeVar('T')


@overload
def omit(data: dict[Key, T], /, keys: Iterable[Key]) -> dict[Key, T]: ...


@overload
def omit(keys: Iterable[Key], /) -> Callable[[dict[Key, T]], dict[Key, T]]: ...


@make_data_last
def omit(data: dict[Key, T], keys: Iterable[Key], /) -> dict[Key, T]:
    return {k: v for k, v in data.items() if k not in keys}
