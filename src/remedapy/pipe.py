from collections.abc import Callable
from typing import Any, TypeVar, overload

A = TypeVar('A')
B = TypeVar('B')
C = TypeVar('C')
D = TypeVar('D')
E = TypeVar('E')
F = TypeVar('F')
G = TypeVar('G')
H = TypeVar('H')
I = TypeVar('I')
J = TypeVar('J')
K = TypeVar('K')
L = TypeVar('L')
M = TypeVar('M')
N = TypeVar('N')
O = TypeVar('O')
P = TypeVar('P')


@overload
def pipe(data: A, funcA: Callable[[A], B], /) -> B: ...


@overload
def pipe(data: A, funcA: Callable[[A], B], funcB: Callable[[B], C], /) -> C: ...


@overload
def pipe(data: A, funcA: Callable[[A], B], funcB: Callable[[B], C], funcC: Callable[[C], D], /) -> D: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    /,
) -> E: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    /,
) -> F: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    /,
) -> G: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    /,
) -> H: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    /,
) -> I: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    /,
) -> J: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    /,
) -> K: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    funcK: Callable[[K], L],
    /,
) -> L: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    funcK: Callable[[K], L],
    funcL: Callable[[L], M],
    /,
) -> M: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    funcK: Callable[[K], L],
    funcL: Callable[[L], M],
    funcM: Callable[[M], N],
    /,
) -> N: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    funcK: Callable[[K], L],
    funcL: Callable[[L], M],
    funcM: Callable[[M], N],
    funcN: Callable[[N], O],
    /,
) -> O: ...


@overload
def pipe(
    data: A,
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    funcK: Callable[[K], L],
    funcL: Callable[[L], M],
    funcM: Callable[[M], N],
    funcN: Callable[[N], O],
    funcO: Callable[[O], P],
    /,
) -> P: ...


@overload
def pipe(funcA: Callable[[A], B], /) -> Callable[[A], B]: ...


@overload
def pipe(funcA: Callable[[A], B], funcB: Callable[[B], C], /) -> Callable[[A], C]: ...


@overload
def pipe(funcA: Callable[[A], B], funcB: Callable[[B], C], funcC: Callable[[C], D], /) -> Callable[[A], D]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    /,
) -> Callable[[A], E]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    /,
) -> Callable[[A], F]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    /,
) -> Callable[[A], G]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    /,
) -> Callable[[A], H]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    /,
) -> Callable[[A], I]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    /,
) -> Callable[[A], J]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    /,
) -> Callable[[A], K]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    funcK: Callable[[K], L],
    /,
) -> Callable[[A], L]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    funcK: Callable[[K], L],
    funcL: Callable[[L], M],
    /,
) -> Callable[[A], M]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    funcK: Callable[[K], L],
    funcL: Callable[[L], M],
    funcM: Callable[[M], N],
    /,
) -> Callable[[A], N]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    funcK: Callable[[K], L],
    funcL: Callable[[L], M],
    funcM: Callable[[M], N],
    funcN: Callable[[N], O],
    /,
) -> Callable[[A], O]: ...


@overload
def pipe(
    funcA: Callable[[A], B],
    funcB: Callable[[B], C],
    funcC: Callable[[C], D],
    funcD: Callable[[D], E],
    funcE: Callable[[E], F],
    funcF: Callable[[F], G],
    funcG: Callable[[G], H],
    funcH: Callable[[H], I],
    funcI: Callable[[I], J],
    funcJ: Callable[[J], K],
    funcK: Callable[[K], L],
    funcL: Callable[[L], M],
    funcM: Callable[[M], N],
    funcN: Callable[[N], O],
    funcO: Callable[[O], P],
    /,
) -> Callable[[A], P]: ...


def pipe(*args: Any) -> Any:
    x = args[0]
    if callable(x):
        return lambda a: pipe(a, *args)  # pyright: ignore[reportUnknownVariableType, reportUnknownArgumentType, reportUnknownLambdaType]
    for fn in args[1:]:
        x = fn(x)
    return x
