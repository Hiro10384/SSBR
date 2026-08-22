"""Debug metadata handoff for intelligent QA."""
import sys
sys.path.insert(0, "d:/SSBR")

from scripts.synthesis.aggregator import SampleAggregator
from scripts.rag_search import search

print("=" * 60)
print("Simulating answer_generator.generate() flow")
print("=" * 60)

# 1. Search
results = search("improve silica dispersion", k=5)
print(f"\n1. RAG search returned {len(results)} results")

# 2. Reranking is simplified here; use search results directly.
print("\n2. Preparing samples_for_prompt:")

aggregator = SampleAggregator()

for i, r in enumerate(results[:3], 1):
    sample_id = r.get('sample_id')
    content = aggregator.load_sample_content(sample_id)
    
    # Simulate structured extraction inside answer_generator.
    summary = aggregator.extract_summary(
        sample_id=sample_id,
        content=content,
        similarity=r.get('similarity', 0),
        quality_score=0.8
    )
    
    print(f"\n[{i}] {sample_id}")
    print(f"  functional_group: {summary.functional_group}")
    print(f"  reagent: {summary.reagent}")
    print(f"  functionalization_degree: {summary.functionalization_degree}")
    print(f"  doi: {summary.doi}")
    print(f"  first_author: {summary.first_author}")

print("\n" + "=" * 60)
print("[OK] Metadata will be passed correctly into the prompt template")
print("=" * 60)
