from collections.abc import Callable
from typing import Any


def do_nothing() -> Callable[..., None]:
    def fn(*args: Any, **kwargs: Any) -> None:
        pass

    return fn
