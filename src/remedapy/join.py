from collections.abc import Callable, Iterable
from typing import Any, TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def join(data: Iterable[Any], glue: str, /) -> str: ...


@overload
def join(glue: str, /) -> Callable[[Iterable[Any]], str]: ...


@make_data_last
def join(
    data: Iterable[Any],
    glue: str,
    /,
) -> str:
    return glue.join(str(x) for x in data)
