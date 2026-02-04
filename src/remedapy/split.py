import re
from collections.abc import Callable
from typing import overload

Separator = str | re.Pattern[str]


@overload
def split(s: str, separator: Separator, limit: int, /) -> list[str]: ...


@overload
def split(s: str, separator: Separator, /) -> list[str]: ...


@overload
def split(separator: Separator, limit: int, /) -> Callable[[str], list[str]]: ...


@overload
def split(separator: Separator, /) -> Callable[[str], list[str]]: ...


def _split(s: str, separator: Separator | re.Pattern[str], limit: int | None = None, /) -> list[str]:
    if limit is not None:
        return re.split(separator, s, maxsplit=limit)
    return re.split(separator, s)


def split(  # pyright: ignore[reportInconsistentOverload]
    s: str,
    separator: Separator | re.Pattern[str] | int | None = None,
    limit: int | None = None,
    /,
) -> list[str] | Callable[[str], list[str]]:
    if isinstance(separator, (str, re.Pattern)):
        return _split(s, separator, limit)
    return lambda x: _split(x, s, separator)
