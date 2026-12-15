from typing import Literal

Kind = Literal["unauthorized", "forbidden", "not_found", "rule", "invalid", "internal"]


class BusinessError(Exception):
    def __init__(self, kind: Kind, message: str) -> None:
        super().__init__(message)
        self.kind: Kind = kind
        self.message = message
