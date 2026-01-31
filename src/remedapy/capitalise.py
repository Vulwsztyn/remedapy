from collections.abc import Callable
from typing import overload


@overload
def capitalise(s: str, /) -> str: ...


@overload
def capitalise() -> Callable[[str], str]: ...


def capitalise(s: str | None = None) -> str | Callable[[str], str]:
    if s is None:
        return capitalise
    if not s:
        return s
    return f'{s[0].upper()}{s[1:]}'
