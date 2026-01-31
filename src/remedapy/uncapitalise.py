from collections.abc import Callable
from typing import overload


@overload
def uncapitalise(s: str, /) -> str: ...


@overload
def uncapitalise() -> Callable[[str], str]: ...


def uncapitalise(s: str | None = None) -> str | Callable[[str], str]:
    if s is None:
        return uncapitalise
    if not s:
        return s
    return f'{s[0].lower()}{s[1:]}'
