import re
from collections.abc import Callable
from typing import overload

from remedapy.decorator import make_data_last

Separator = str | re.Pattern[str]


@overload
def split(s: str, separator: Separator, /, *, limit: int | None = None) -> list[str]: ...


@overload
def split(separator: Separator, /, *, limit: int | None = None) -> Callable[[str], list[str]]: ...


@make_data_last
def split(  # pyright: ignore[reportInconsistentOverload]
    s: str,
    separator: Separator | re.Pattern[str],
    /,
    *,
    limit: int | None = None,
) -> list[str] | Callable[[str], list[str]]:
    if limit is not None:
        return re.split(separator, s, maxsplit=limit)
    return re.split(separator, s)
