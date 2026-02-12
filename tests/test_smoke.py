from platform_bootstrap.bootstrap import bootstrap_repo


def test_bootstrap_dry_run_smoke() -> None:
    bootstrap_repo(
        owner="octo-org",
        repo="demo",
        default_branch="main",
        codeowners="@octo-org/platform",
        dry_run=True,
    )
