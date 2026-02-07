from collections.abc import Callable
from typing import overload

import remedapy as R
from remedapy.decorator import make_data_last


@overload
def to_title_case(s: str, /, *, preserveConsecutiveUppercase: bool = True) -> str: ...


@overload
def to_title_case(*, preserveConsecutiveUppercase: bool = True) -> Callable[[str], str]: ...


@make_data_last
def to_title_case(s: str, /, *, preserveConsecutiveUppercase: bool = True) -> str:
    return R.pipe(
        s,
        # TODO 1: no params when
        # TODO 2: no parens lowercase
        # R.when(lambda _: not preserveConsecutiveUppercase, R.to_lower_case()),
        R.when(lambda x: all(not x.islower() for x in x), R.to_lower_case),
        R.to_words,
        R.when(lambda _: not preserveConsecutiveUppercase, R.map(R.to_lower_case())),
        R.map(R.capitalise),
        R.join(' '),
    )
