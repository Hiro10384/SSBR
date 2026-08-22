#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
RAG retrieval evaluation script for the SSBR English project.

This script quantitatively evaluates retrieval accuracy for the SSBR
recommendation system. It is independent of the main runtime and is intended
for academic/evaluation use.

Metrics:
- Hit@K: whether Top-K results contain at least one relevant sample
- Precision@K: share of relevant + acceptable samples in Top-K results
- MRR (Mean Reciprocal Rank): reciprocal rank of the first relevant sample

Usage:
    python scripts/evaluate_rag.py
    python scripts/evaluate_rag.py --top-k 5 --output evaluation/report.md
"""

import sys
from pathlib import Path

# Add project paths
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

import argparse
import math
import yaml
from datetime import datetime
from dataclasses import dataclass
from typing import Any

from rag_search import RAGSearchEngine


@dataclass
class EvaluationResult:
    """Evaluation result for one test case."""
    query_id: str
    query: str
    category: str
    top_k_results: list[str]
    relevant: list[str]
    acceptable: list[str]
    hit: bool
    precision: float
    reciprocal_rank: float
    expected_sample_recall: float
    average_precision: float
    ndcg: float
    source_coverage: float
    first_relevant_rank: int
    stage_timings_ms: dict[str, int]
    retrieval_diagnostics: dict[str, Any]


def load_test_cases(yaml_path: Path) -> list[dict]:
    """Load evaluation test cases."""
    with open(yaml_path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    return data.get('test_cases', [])


def evaluate_single_query(
    engine: RAGSearchEngine,
    test_case: dict,
    top_k: int
) -> EvaluationResult:
    """Evaluate a single query."""
    query = test_case['query']
    relevant = set(test_case.get('relevant', []))
    acceptable = set(test_case.get('acceptable', []))
    
    # Run retrieval.
    results = engine.search(query, k=top_k)
    top_k_results = [r.sample_id for r in results]
    retrieved_sources = {_source_for_sample_id(sample_id) for sample_id in top_k_results}
    required_sources = {_source_for_sample_id(sample_id) for sample_id in relevant}
    if not required_sources:
        required_sources = {"journal"}
    
    # Calculate Hit@K.
    hit = bool(relevant & set(top_k_results))
    
    # Calculate Precision@K.
    relevant_or_acceptable = relevant | acceptable
    correct_count = sum(1 for r in top_k_results if r in relevant_or_acceptable)
    precision = correct_count / len(top_k_results) if top_k_results else 0.0
    
    # Calculate Reciprocal Rank.
    first_relevant_rank = 0
    for i, sample_id in enumerate(top_k_results, 1):
        if sample_id in relevant:
            first_relevant_rank = i
            break
    reciprocal_rank = 1.0 / first_relevant_rank if first_relevant_rank > 0 else 0.0

    relevant_count = sum(1 for sample_id in top_k_results if sample_id in relevant)
    expected_sample_recall = relevant_count / len(relevant) if relevant else 0.0
    average_precision = _average_precision(top_k_results, relevant)
    ndcg = _ndcg(top_k_results, relevant)
    source_coverage = len(retrieved_sources & required_sources) / len(required_sources)
    
    return EvaluationResult(
        query_id=test_case['id'],
        query=query,
        category=test_case.get('category', 'uncategorized'),
        top_k_results=top_k_results,
        relevant=list(relevant),
        acceptable=list(acceptable),
        hit=hit,
        precision=precision,
        reciprocal_rank=reciprocal_rank,
        expected_sample_recall=expected_sample_recall,
        average_precision=average_precision,
        ndcg=ndcg,
        source_coverage=source_coverage,
        first_relevant_rank=first_relevant_rank,
        stage_timings_ms=dict(getattr(engine, "last_stage_timings_ms", {}) or {}),
        retrieval_diagnostics=dict(getattr(engine, "last_diagnostics", {}) or {}),
    )


def _source_for_sample_id(sample_id: str) -> str:
    return "thesis" if str(sample_id).startswith("THESIS-") else "journal"


def _average_precision(results: list[str], relevant: set[str]) -> float:
    if not relevant:
        return 0.0
    hits = 0
    precision_sum = 0.0
    for rank, sample_id in enumerate(results, 1):
        if sample_id in relevant:
            hits += 1
            precision_sum += hits / rank
    return precision_sum / len(relevant)


def _ndcg(results: list[str], relevant: set[str]) -> float:
    if not relevant:
        return 0.0
    dcg = 0.0
    for rank, sample_id in enumerate(results, 1):
        if sample_id in relevant:
            dcg += 1.0 / math.log2(rank + 1)
    ideal_hits = min(len(relevant), len(results))
    idcg = sum(1.0 / math.log2(rank + 1) for rank in range(1, ideal_hits + 1))
    return dcg / idcg if idcg else 0.0


def run_evaluation(
    engine: RAGSearchEngine,
    test_cases: list[dict],
    top_k: int
) -> list[EvaluationResult]:
    """Run the full evaluation."""
    results = []
    for i, test_case in enumerate(test_cases, 1):
        print(f"  [{i}/{len(test_cases)}] Evaluating: {test_case['query'][:40]}...")
        result = evaluate_single_query(engine, test_case, top_k)
        results.append(result)
    return results


def calculate_metrics(results: list[EvaluationResult]) -> dict:
    """Calculate aggregate metrics."""
    n = len(results)
    if n == 0:
        return {}
    
    hit_count = sum(1 for r in results if r.hit)
    avg_precision = sum(r.precision for r in results) / n
    mrr = sum(r.reciprocal_rank for r in results) / n
    avg_expected_sample_recall = sum(r.expected_sample_recall for r in results) / n
    mean_average_precision = sum(r.average_precision for r in results) / n
    avg_ndcg = sum(r.ndcg for r in results) / n
    avg_source_coverage = sum(r.source_coverage for r in results) / n
    
    # Aggregate by category.
    categories = {}
    for r in results:
        cat = r.category
        if cat not in categories:
            categories[cat] = {'hit': 0, 'total': 0, 'precision_sum': 0}
        categories[cat]['total'] += 1
        categories[cat]['hit'] += int(r.hit)
        categories[cat]['precision_sum'] += r.precision
    
    category_metrics = {}
    for cat, data in categories.items():
        category_metrics[cat] = {
            'hit_rate': data['hit'] / data['total'],
            'avg_precision': data['precision_sum'] / data['total'],
            'count': data['total']
        }
    
    return {
        'total_queries': n,
        'hit_rate': hit_count / n,
        'avg_precision': avg_precision,
        'mrr': mrr,
        'expected_sample_recall': avg_expected_sample_recall,
        'map': mean_average_precision,
        'ndcg': avg_ndcg,
        'source_coverage': avg_source_coverage,
        'hit_count': hit_count,
        'by_category': category_metrics
    }


def generate_report(
    results: list[EvaluationResult],
    metrics: dict,
    top_k: int,
    output_path: Path
) -> str:
    """Generate a Markdown evaluation report."""
    
    report = f"""# RAG Retrieval Evaluation Report

**Generated At**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**Evaluation Parameter**: Top-K = {top_k}  
**Test Case Count**: {metrics['total_queries']}

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Hit Rate@{top_k}** | {metrics['hit_rate']:.1%} ({metrics['hit_count']}/{metrics['total_queries']}) | Share of queries whose Top-{top_k} results include at least one relevant sample |
| **Avg Precision@{top_k}** | {metrics['avg_precision']:.1%} | Average share of relevant or acceptable samples in Top-{top_k} results |
| **MRR** | {metrics['mrr']:.3f} | Mean Reciprocal Rank of the first relevant result |
| **Expected Sample Recall@{top_k}** | {metrics['expected_sample_recall']:.1%} | Average share of expected relevant samples retrieved |
| **MAP@{top_k}** | {metrics['map']:.3f} | Mean average precision over expected relevant samples |
| **nDCG@{top_k}** | {metrics['ndcg']:.3f} | Ranking quality for expected relevant samples |
| **Source Coverage@{top_k}** | {metrics['source_coverage']:.1%} | Required journal/thesis source coverage |

---

## 2. Metrics By Category

| Category | Query Count | Hit Rate | Avg Precision |
|------|--------|----------|---------------|
"""
    
    for cat, data in sorted(metrics['by_category'].items()):
        report += f"| {cat} | {data['count']} | {data['hit_rate']:.1%} | {data['avg_precision']:.1%} |\n"
    
    report += """
---

## 3. Detailed Results

"""
    
    for r in results:
        hit_mark = "✅" if r.hit else "❌"
        report += f"""### {r.query_id}: {r.query}

- **Category**: {r.category}
- **Hit**: {hit_mark} (first relevant rank: {r.first_relevant_rank if r.first_relevant_rank > 0 else 'N/A'})
- **Precision@{top_k}**: {r.precision:.1%}
- **Expected Sample Recall@{top_k}**: {r.expected_sample_recall:.1%}
- **AP@{top_k} / nDCG@{top_k}**: {r.average_precision:.3f} / {r.ndcg:.3f}
- **Source Coverage@{top_k}**: {r.source_coverage:.1%}
- **Labeled Relevant**: {', '.join(r.relevant)}
- **Retrieved Results**: {', '.join(r.top_k_results)}
- **Stage Timings (ms)**: {r.stage_timings_ms}
- **Retrieval Diagnostics**: intent={r.retrieval_diagnostics.get('intent')}, embedding_cache_hit={r.retrieval_diagnostics.get('embedding_cache_hit')}, dense={r.retrieval_diagnostics.get('dense_result_count')}, lexical={r.retrieval_diagnostics.get('lexical_result_count')}, fused={r.retrieval_diagnostics.get('fused_result_count')}

"""
    
    report += """---

## 4. Evaluation Method

### 4.1 Metric Definitions

- **Hit Rate@K**: Whether the system returns at least one relevant sample in Top-K results.
- **Precision@K**: Share of relevant or acceptable samples in Top-K results.
- **MRR (Mean Reciprocal Rank)**: How early the first relevant sample appears.
- **Expected Sample Recall@K**: Share of expected relevant samples retrieved in Top-K.
- **MAP/nDCG@K**: Ranking-sensitive quality metrics over expected relevant samples.
- **Source Coverage@K**: Whether required journal/thesis source classes appear in Top-K.

### 4.2 Labels

- **relevant**: Directly relevant samples; at least one is required for a hit.
- **acceptable**: Related samples that improve Precision but do not affect Hit.

### 4.3 Limitations

- The test set is intentionally compact and is best used as a regression check.
- Labels include expert judgment and may be refined as the corpus evolves.
- Retrieval difficulty is constrained by the current local knowledge-base size.

---

*Generated automatically by `scripts/evaluate_rag.py` for the SSBR English project.*
"""
    
    # Write output file.
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(report)
    
    return report


def main():
    parser = argparse.ArgumentParser(description='RAG retrieval evaluation for the SSBR English project')
    parser.add_argument('--top-k', type=int, default=5, help='Top-K value (default: 5)')
    parser.add_argument('--test-file', type=str, 
                        default='evaluation/test_queries.yaml',
                        help='Path to the English test-case YAML file')
    parser.add_argument('--output', type=str,
                        default='evaluation/report.md',
                        help='Evaluation report output path')
    args = parser.parse_args()
    
    print("=" * 60)
    print("RAG Retrieval Evaluation")
    print("=" * 60)
    print()
    
    # Initialize retrieval engine.
    print("[1/4] Initializing retrieval engine...")
    engine = RAGSearchEngine()
    
    if not engine.embedding_service.is_available():
        print("[FAIL] Embedding service is unavailable; evaluation cannot run")
        sys.exit(1)
    
    print(f"  Searchable sample count: {len(engine._get_all_summaries())}")
    
    # Load test cases.
    print("[2/4] Loading test cases...")
    test_file = PROJECT_ROOT / args.test_file
    if not test_file.exists():
        print(f"[FAIL] Test file not found: {test_file}")
        sys.exit(1)
    
    test_cases = load_test_cases(test_file)
    print(f"  Test case count: {len(test_cases)}")
    
    # Run evaluation.
    print(f"[3/4] Running evaluation (Top-K = {args.top_k})...")
    results = run_evaluation(engine, test_cases, args.top_k)
    
    # Calculate metrics.
    metrics = calculate_metrics(results)
    
    # Generate report.
    print("[4/4] Generating evaluation report...")
    output_path = PROJECT_ROOT / args.output
    generate_report(results, metrics, args.top_k, output_path)
    
    print()
    print("=" * 60)
    print("Evaluation complete")
    print("=" * 60)
    print()
    print("Overall metrics:")
    print(f"   Hit Rate@{args.top_k}: {metrics['hit_rate']:.1%} ({metrics['hit_count']}/{metrics['total_queries']})")
    print(f"   Avg Precision@{args.top_k}: {metrics['avg_precision']:.1%}")
    print(f"   MRR: {metrics['mrr']:.3f}")
    print(f"   Expected Sample Recall@{args.top_k}: {metrics['expected_sample_recall']:.1%}")
    print(f"   MAP@{args.top_k}: {metrics['map']:.3f}")
    print(f"   nDCG@{args.top_k}: {metrics['ndcg']:.3f}")
    print(f"   Source Coverage@{args.top_k}: {metrics['source_coverage']:.1%}")
    print()
    print(f"Report saved: {output_path}")


if __name__ == "__main__":
    main()
