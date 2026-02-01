from typing import Any


class Spy:
    def __init__(self):
        self.calls: list[tuple[Any, ...]] = []

    def __call__(self, *args: Any):
        self.calls.append(args)
