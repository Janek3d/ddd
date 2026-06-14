class DomainError(Exception):
    """Base class for domain-layer errors."""


class InvalidFlowRecord(DomainError):
    """Raised when flow record data violates domain invariants."""


class FlowNotFound(DomainError):
    """Raised when a requested flow record does not exist."""
