"""Exception classes for the SSBR RAG QA system."""


class QAError(Exception):
    """Base exception for QA system errors."""

    def __init__(self, message: str, code: str = "QA000"):
        self.message = message
        self.code = code
        super().__init__(f"[{code}] {message}")


class EmptyQueryError(QAError):
    """Raised when query is empty or whitespace only."""

    def __init__(self, message: str = "Query is empty."):
        super().__init__(message, code="QA001")


class QueryTooLongError(QAError):
    """Raised when query exceeds maximum length."""

    def __init__(self, length: int, max_length: int = 1000):
        message = f"Query exceeds {max_length} characters (current: {length})."
        super().__init__(message, code="QA002")


class EmbeddingError(QAError):
    """Raised when embedding API call fails."""

    def __init__(self, message: str = "Embedding API call failed.", original_error: Exception = None):
        self.original_error = original_error
        super().__init__(message, code="QA003")


class RerankError(QAError):
    """Raised when reranking model fails."""

    def __init__(self, message: str = "Reranker model load or inference failed.", original_error: Exception = None):
        self.original_error = original_error
        super().__init__(message, code="QA004")


class GenerationError(QAError):
    """Raised when LLM API call fails."""

    def __init__(self, message: str = "LLM API call failed.", original_error: Exception = None):
        self.original_error = original_error
        super().__init__(message, code="QA005")


class NoSamplesError(QAError):
    """Raised when no samples are available for search."""

    def __init__(self, message: str = "No searchable samples are available."):
        super().__init__(message, code="QA006")


class InvalidSampleError(QAError):
    """Raised when sample data is invalid or corrupted."""

    def __init__(self, sample_id: str, reason: str = "data is invalid"):
        message = f"Sample {sample_id} {reason}."
        super().__init__(message, code="QA007")


class CacheError(QAError):
    """Raised when cache operations fail."""

    def __init__(self, message: str = "Cache operation failed.", original_error: Exception = None):
        self.original_error = original_error
        super().__init__(message, code="QA008")


class TimeoutError(QAError):
    """Raised when operation exceeds timeout."""

    def __init__(self, operation: str, timeout_seconds: float):
        message = f"{operation} timed out after {timeout_seconds} seconds."
        super().__init__(message, code="QA009")


class InsufficientDataError(QAError):
    """Raised when too few relevant samples are available."""

    def __init__(self, required: int, actual: int, operation: str):
        self.required = required
        self.actual = actual
        self.operation = operation
        message = f"{operation} requires at least {required} relevant samples; found {actual}."
        super().__init__(message, code="QA010")


class ExtrapolationBoundaryError(QAError):
    """Raised when a requested value exceeds the supported extrapolation range."""

    def __init__(self, query_value: float, allowed_range: tuple, unit: str):
        self.query_value = query_value
        self.allowed_range = allowed_range
        self.unit = unit
        message = (
            f"Requested value {query_value} {unit} exceeds the allowed range "
            f"[{allowed_range[0]:.1f}, {allowed_range[1]:.1f}] {unit}."
        )
        super().__init__(message, code="QA011")


class ConflictingTargetsError(QAError):
    """Raised when requested target properties conflict."""

    def __init__(self, conflicts: list, suggestion: str):
        self.conflicts = conflicts
        self.suggestion = suggestion
        conflict_str = ", ".join(f"{a} vs {b}" for a, b in conflicts)
        message = f"Target properties conflict: {conflict_str}. Suggestion: {suggestion}"
        super().__init__(message, code="QA012")


def handle_generation_error(error: Exception) -> str:
    """Generate a user-friendly fallback message when LLM generation fails."""

    return """## Answer Generation Issue

The AI answer generator is temporarily unavailable. You can still use the retrieved sample list below as grounded evidence.

**Error**: {}

**Next steps**
- Retry after a moment.
- Inspect the recommended samples directly.
- Try a narrower query with terms such as silica dispersion, rolling resistance, wet grip, Tg, or Payne effect.
""".format(str(error)[:100])


def is_retriable_error(error: QAError) -> bool:
    """Return True if the operation may succeed on retry."""

    retriable_codes = {"QA003", "QA004", "QA005", "QA009"}
    return error.code in retriable_codes
