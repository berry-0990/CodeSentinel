import json
from pathlib import Path
from urllib.parse import urlparse

from github import Github
from github.GithubException import GithubException

from app.core.config import settings

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sample_repos.json"


class GithubService:
    def __init__(self) -> None:
        self._client = Github(settings.GITHUB_TOKEN) if settings.GITHUB_TOKEN else None

    @staticmethod
    def _parse_repo(repo_url: str) -> tuple[str, str]:
        parsed = urlparse(repo_url)
        parts = parsed.path.strip("/").split("/")
        if len(parts) < 2:
            raise ValueError("Invalid repository URL.")
        owner, repo = parts[0], parts[1].replace(".git", "")
        return owner, repo

    def list_sample_repositories(self) -> list[dict]:
        with DATA_PATH.open("r", encoding="utf-8") as handle:
            repos = json.load(handle)
        return [
            {
                "owner": repo["owner"],
                "repo": repo["repo"],
                "repo_url": f"https://github.com/{repo['owner']}/{repo['repo']}",
                "description": repo["description"],
            }
            for repo in repos
        ]

    def get_repository_snapshot(
        self, repo_url: str, pr_number: int | None = None
    ) -> dict:
        owner, repo = self._parse_repo(repo_url)
        if not self._client:
            return self._load_mock_snapshot(owner, repo, pr_number)

        try:
            gh_repo = self._client.get_repo(f"{owner}/{repo}")
            files: list[dict] = []
            if pr_number:
                pull = gh_repo.get_pull(pr_number)
                for changed in pull.get_files()[:20]:
                    files.append(
                        {
                            "path": changed.filename,
                            "content": changed.patch or "",
                        }
                    )
            else:
                for item in gh_repo.get_contents("")[:15]:
                    if item.type == "file" and item.path.endswith(
                        (".py", ".js", ".ts", ".java", ".go")
                    ):
                        decoded = item.decoded_content.decode("utf-8", errors="ignore")
                        files.append({"path": item.path, "content": decoded})

            if not files:
                return self._load_mock_snapshot(owner, repo, pr_number)

            return {
                "owner": owner,
                "repo": repo,
                "pr_number": pr_number,
                "files": files,
                "source": "github-live",
            }
        except (GithubException, Exception):
            return self._load_mock_snapshot(owner, repo, pr_number)

    def _load_mock_snapshot(
        self, owner: str, repo: str, pr_number: int | None
    ) -> dict:
        with DATA_PATH.open("r", encoding="utf-8") as handle:
            repos = json.load(handle)

        matched = next(
            (
                r
                for r in repos
                if r["owner"].lower() == owner.lower() and r["repo"].lower() == repo.lower()
            ),
            repos[0],
        )
        return {
            "owner": matched["owner"],
            "repo": matched["repo"],
            "pr_number": pr_number,
            "files": matched["files"],
            "source": "mock-fixture",
        }


github_service = GithubService()
