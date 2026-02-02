from collections.abc import Callable
from typing import TypeVar

T = TypeVar('T')


def constant(x: T, /) -> Callable[[], T]:
    def fn() -> T:
        return x

    return fn
