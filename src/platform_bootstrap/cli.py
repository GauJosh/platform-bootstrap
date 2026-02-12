from __future__ import annotations

import argparse
import sys

from platform_bootstrap.bootstrap import bootstrap_repo


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="platform-bootstrap",
        description="Bootstrap a GitHub repository with baseline files and policies.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    bootstrap_parser = subparsers.add_parser(
        "bootstrap", help="Apply baseline bootstrap to a repository"
    )
    bootstrap_parser.add_argument("--owner", required=True)
    bootstrap_parser.add_argument("--repo", required=True)
    bootstrap_parser.add_argument("--default-branch", default="main")
    bootstrap_parser.add_argument("--codeowners", required=True)
    bootstrap_parser.add_argument("--dry-run", action="store_true")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "bootstrap":
        bootstrap_repo(
            owner=args.owner,
            repo=args.repo,
            default_branch=args.default_branch,
            codeowners=args.codeowners,
            dry_run=args.dry_run,
        )
        return 0

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
