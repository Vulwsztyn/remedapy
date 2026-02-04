from collections.abc import Callable
from functools import singledispatch
from typing import overload


@overload
def slice_string(s: str, start: int, end: int, /) -> str: ...


@overload
def slice_string(s: str, start: int, /) -> str: ...


@overload
def slice_string(start: int, end: int, /) -> Callable[[str], str]: ...


@overload
def slice_string(start: int, /) -> Callable[[str], str]: ...


@singledispatch
def slice_string(s: str, start: int, end: int | None = None, /) -> str:
    if end is None:
        return s[start:]
    return s[start:end]


@slice_string.register  # pyright: ignore[reportFunctionMemberAccess]
def _(start: int, end: int | None = None, /) -> Callable[[str], str]:
    return lambda s: slice_string(s, start, end)  # pyright: ignore[reportArgumentType]
