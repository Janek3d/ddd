from __future__ import annotations

from django.conf import settings

from netflow.domain.repositories.flow_repository import FlowRepository
from netflow.infrastructure.repositories.csv_flow_repository import CsvFlowRepository
from netflow.infrastructure.repositories.elasticsearch_flow_repository import (
    ElasticsearchFlowRepository,
)


def get_flow_repository() -> FlowRepository:
    """Return the configured FlowRepository implementation."""
    backend = settings.FLOW_REPOSITORY_BACKEND

    if backend == "csv":
        return CsvFlowRepository(settings.NETFLOW_CSV_PATH)

    if backend == "elasticsearch":
        return ElasticsearchFlowRepository(
            url=settings.ELASTICSEARCH_URL,
            index=settings.ELASTICSEARCH_INDEX,
        )

    raise ValueError(
        f"Unknown FLOW_REPOSITORY_BACKEND: {backend!r}. "
        "Expected 'csv' or 'elasticsearch'."
    )
