from __future__ import annotations

from dataclasses import dataclass
import os
from typing import Optional

import requests


@dataclass
class GitHubClient:
    token: Optional[str]
    dry_run: bool = False
    base_url: str = "https://api.github.com"

    @classmethod
    def from_env(cls, *, dry_run: bool = False) -> "GitHubClient":
        token = os.getenv("GITHUB_TOKEN")
        if not token and not dry_run:
            raise ValueError("GITHUB_TOKEN is required for non-dry-run operations.")
        if not token and dry_run:
            print("[dry-run] GITHUB_TOKEN not set; using unauthenticated mode.")
        return cls(token=token, dry_run=dry_run)

    def _headers(self) -> dict:
        headers = {"Accept": "application/vnd.github+json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers

    def ensure_repo(self, owner: str, repo: str) -> bool:
        if self.dry_run:
            print(f"[dry-run] ensure repo exists: {owner}/{repo}")
            return True
        url = f"{self.base_url}/repos/{owner}/{repo}"
        response = requests.get(url, headers=self._headers(), timeout=10)
        if response.status_code == 200:
            return True
        if response.status_code == 404:
            return False
        raise RuntimeError(
            f"GitHub API error ({response.status_code}): {response.text}"
        )

    def upsert_file(
        self,
        *,
        owner: str,
        repo: str,
        path: str,
        content: str,
        message: str,
        branch: str,
    ) -> None:
        if self.dry_run:
            print(
                "[dry-run] upsert file: "
                f"{owner}/{repo}:{path} (branch={branch})"
            )
            return
        raise NotImplementedError(
            "TODO: Implement GitHub contents API call for upserting files."
        )

    def set_branch_protection(self, *, owner: str, repo: str, branch: str) -> None:
        if self.dry_run:
            print(
                "[dry-run] set branch protection: "
                f"{owner}/{repo}:{branch}"
            )
            return
        raise NotImplementedError(
            "TODO: Implement branch protection API call."
        )
