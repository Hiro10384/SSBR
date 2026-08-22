# SSBR Utility Functions
# Package initialization

from .yaml_parser import (
    parse_yaml_frontmatter as parse_yaml_frontmatter,
    extract_yaml_data as extract_yaml_data,
    extract_markdown_body as extract_markdown_body,
)
from .excel_handler import ExcelHandler as ExcelHandler
from .embedding import EmbeddingService as EmbeddingService, EmbeddingError as EmbeddingError
from .similarity import (
    cosine_similarity as cosine_similarity,
    batch_cosine_similarity as batch_cosine_similarity,
    classify_relevance as classify_relevance,
)
from .validators import (
    validate_sample_id as validate_sample_id,
    validate_yaml_required_fields as validate_yaml_required_fields,
)
from .query_preprocessor import preprocess_query as preprocess_query, QueryPreprocessor as QueryPreprocessor
