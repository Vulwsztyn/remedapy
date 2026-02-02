from collections.abc import Callable
from typing import TypeVar

T = TypeVar('T')


def identity() -> Callable[[T], T]:
    def fn(x: T) -> T:
        return x

    return fn
