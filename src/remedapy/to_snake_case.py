from collections.abc import Callable
from typing import overload

import remedapy as R
from remedapy.decorator import make_data_last


@overload
def to_snake_case(s: str, /) -> str: ...


@overload
def to_snake_case() -> Callable[[str], str]: ...


@make_data_last
def to_snake_case(s: str, /) -> str:
    return R.pipe(
        s,
        R.to_lower_case(),  # TODO no parens
        R.to_words,
        R.join('_'),
        R.uncapitalise,
    )
