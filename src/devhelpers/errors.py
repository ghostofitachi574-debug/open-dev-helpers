"""Structured application errors with explicit, serializable context."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any


class StructuredError(Exception):
    """An application error with a stable code and optional safe context."""

    def __init__(
        self,
        code: str,
        message: str,
        *,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        if not code.strip():
            raise ValueError("code must not be empty")
        if not message.strip():
            raise ValueError("message must not be empty")

        super().__init__(message)
        self.code = code
        self.message = message
        self.context = dict(context or {})

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-compatible error representation.

        Context is included as supplied; callers should not put secrets in it.
        """
        return {
            "type": type(self).__name__,
            "code": self.code,
            "message": self.message,
            "context": self.context,
        }
