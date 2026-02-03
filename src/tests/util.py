from typing import Any


class Spy:
    def __init__(self):
        self.calls: list[tuple[Any, ...]] = []

    def __call__(self, *args: Any):
        self.calls.append(args)

    def call_no_args(self):
        self.calls.append(())

    def call_one_int_arg(self, x: int):
        self.calls.append((x,))
