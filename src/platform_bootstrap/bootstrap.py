from __future__ import annotations

from dataclasses import dataclass

from platform_bootstrap.github_client import GitHubClient


@dataclass
class BootstrapOptions:
    owner: str
    repo: str
    default_branch: str
    codeowners: str
    dry_run: bool = False


def _codeowners_content(codeowners: str) -> str:
    return f"* {codeowners}\n"


def _security_md() -> str:
    return (
        "# Security Policy\n\n"
        "If you discover a security issue, please report it privately.\n"
        "Do not open public issues with sensitive details.\n"
    )


def _contributing_md() -> str:
    return (
        "# Contributing\n\n"
        "Thanks for your interest in improving this project.\n"
        "Please open an issue to discuss major changes before submitting a PR.\n"
    )


def _ci_workflow() -> str:
    return (
        "name: CI\n\n"
        "on:\n"
        "  push:\n"
        "    branches: [\"main\"]\n"
        "  pull_request:\n\n"
        "jobs:\n"
        "  test:\n"
        "    runs-on: ubuntu-latest\n"
        "    strategy:\n"
        "      matrix:\n"
        "        python-version: [\"3.10\", \"3.11\", \"3.12\"]\n"
        "    steps:\n"
        "      - uses: actions/checkout@v4\n"
        "      - uses: actions/setup-python@v5\n"
        "        with:\n"
        "          python-version: ${{ matrix.python-version }}\n"
        "      - name: Install\n"
        "        run: python -m pip install -e .\n"
        "      - name: Test\n"
        "        run: pytest\n"
    )


def bootstrap_repo(
    *,
    owner: str,
    repo: str,
    default_branch: str,
    codeowners: str,
    dry_run: bool = False,
) -> None:
    options = BootstrapOptions(
        owner=owner,
        repo=repo,
        default_branch=default_branch,
        codeowners=codeowners,
        dry_run=dry_run,
    )

    client = GitHubClient.from_env(dry_run=options.dry_run)

    if options.dry_run:
        print("[dry-run] starting bootstrap")

    exists = client.ensure_repo(options.owner, options.repo)
    if not exists and not options.dry_run:
        raise NotImplementedError(
            "TODO: Implement repository creation for non-existent repos."
        )

    client.upsert_file(
        owner=options.owner,
        repo=options.repo,
        path="CODEOWNERS",
        content=_codeowners_content(options.codeowners),
        message="chore: add CODEOWNERS",
        branch=options.default_branch,
    )
    client.upsert_file(
        owner=options.owner,
        repo=options.repo,
        path="SECURITY.md",
        content=_security_md(),
        message="chore: add SECURITY policy",
        branch=options.default_branch,
    )
    client.upsert_file(
        owner=options.owner,
        repo=options.repo,
        path="CONTRIBUTING.md",
        content=_contributing_md(),
        message="chore: add CONTRIBUTING guide",
        branch=options.default_branch,
    )
    client.upsert_file(
        owner=options.owner,
        repo=options.repo,
        path=".github/workflows/ci.yml",
        content=_ci_workflow(),
        message="chore: add CI workflow",
        branch=options.default_branch,
    )

    client.set_branch_protection(
        owner=options.owner,
        repo=options.repo,
        branch=options.default_branch,
    )

    if options.dry_run:
        print("[dry-run] bootstrap complete")
