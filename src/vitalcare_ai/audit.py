from __future__ import annotations

from .models import AuditRecord


class InMemoryAuditStore:
    def __init__(self) -> None:
        self._records: list[AuditRecord] = []

    def append(self, record: AuditRecord) -> None:
        self._records.append(record)

    def all(self) -> tuple[AuditRecord, ...]:
        return tuple(self._records)
