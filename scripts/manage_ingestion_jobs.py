"""Admin CLI for SSBR ingestion V2 jobs."""

from __future__ import annotations

import argparse
import json
import sys

from scripts import ingestion_jobs, literature_ingestion


def _print_json(value) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=2))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Manage SSBR ingestion V2 jobs.")
    sub = parser.add_subparsers(dest="command", required=True)

    list_parser = sub.add_parser("list", help="List recent ingestion jobs")
    list_parser.add_argument("--limit", type=int, default=50)

    show_parser = sub.add_parser("show", help="Show one ingestion job")
    show_parser.add_argument("job_id")
    show_parser.add_argument("--events", action="store_true")

    run_parser = sub.add_parser("run-job", help="Run a queued job in the foreground for worker debugging")
    run_parser.add_argument("job_id")

    retry_parser = sub.add_parser("retry-index", help="Retry index refresh for a committed_index_failed job")
    retry_parser.add_argument("job_id")

    rebuild_parser = sub.add_parser("rebuild-index", help="Rebuild one source index")
    rebuild_parser.add_argument("source", choices=sorted(ingestion_jobs.TARGET_KBS))

    clean_parser = sub.add_parser("clean", help="Clean old completed/failed job rows")
    clean_parser.add_argument("--days", type=int, default=30)

    args = parser.parse_args(argv)

    if args.command == "list":
        _print_json([job.to_dict() for job in ingestion_jobs.list_ingestion_jobs(limit=args.limit)])
        return 0
    if args.command == "show":
        data = ingestion_jobs.get_ingestion_job(args.job_id).to_dict()
        if args.events:
            data["events"] = ingestion_jobs.list_ingestion_events(args.job_id)
        _print_json(data)
        return 0
    if args.command == "run-job":
        _print_json(ingestion_jobs.run_ingestion_job(args.job_id).to_dict())
        return 0
    if args.command == "retry-index":
        result = ingestion_jobs.retry_ingestion_job_index(args.job_id)
        _print_json(
            {
                "status": result.status,
                "target_kb": result.target_kb,
                "doc_id": result.doc_id,
                "summary_path": result.summary_path,
                "index_updated": result.index_updated,
                "message": result.message,
            }
        )
        return 0
    if args.command == "rebuild-index":
        updated = literature_ingestion.refresh_source_index(args.source)
        _print_json({"source": args.source, "index_updated": updated})
        return 0
    if args.command == "clean":
        deleted = ingestion_jobs.clean_old_jobs(days=args.days)
        _print_json({"deleted_jobs": deleted, "days": args.days})
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
