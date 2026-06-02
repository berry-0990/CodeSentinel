import json
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path

from app.models.schemas import FileFinding, OwaspSummary, RepoScanResponse, ScanRequest
from app.services.ai_service import ai_service
from app.services.ast_service import ast_service
from app.services.github_service import github_service
from app.services.owasp_rules import OWASP_RULES
from app.services.risk_service import risk_service
from app.services.dynamic_generator import generate_findings

DUMMY_SCAN_PATH = Path(__file__).resolve().parents[1] / "data" / "sample_scans.json"


class ScannerService:
    def get_dummy_scan_payload(self) -> dict:
        with DUMMY_SCAN_PATH.open("r", encoding="utf-8") as handle:
            return json.load(handle)

    def scan_repository(self, payload: ScanRequest) -> RepoScanResponse:
        """Scan a repository and return a response.

        For mock fixtures (source == "mock-fixture"), generate synthetic findings
        based on repository name and file count. For live snapshots, perform
        the original file‑by‑file scan.
        """
        snapshot = github_service.get_repository_snapshot(
            str(payload.repo_url), payload.pr_number
        )
        source = snapshot.get("source", "mock-fixture")
        # Determine findings
        if source == "mock-fixture":
            # Use deterministic synthetic findings
            findings = generate_findings(snapshot["repo"], len(snapshot["files"]))
        else:
            findings: list[dict] = []
            for file_entry in snapshot["files"]:
                findings.extend(self._scan_file(file_entry["path"], file_entry["content"]))
        # Limit number of findings for UI performance
        findings = findings[:30]
        owasp_summary = self._aggregate_owasp(findings)
        risk = risk_service.calculate(findings, len(snapshot["files"]), source)
        ai_summary = ai_service.summarize_scan(findings)
        model_findings = [FileFinding(**finding) for finding in findings]

        return RepoScanResponse(
            repo=snapshot["repo"],
            owner=snapshot["owner"],
            pr_number=snapshot["pr_number"],
            scanned_at=datetime.now(timezone.utc),
            total_files=len(snapshot["files"]),
            findings=model_findings,
            ai_summary=ai_summary,
            owasp_summary=owasp_summary,
            risk=risk,
        )

    def _scan_file(self, file_path: str, content: str) -> list[dict]:
        results: list[dict] = []
        lines = content.splitlines()
        ast_meta = ast_service.analyze_code(file_path, content)
        dangerous_calls = ast_meta.get("dangerous_calls", [])

        for rule in OWASP_RULES:
            for match in re.finditer(rule["pattern"], content, flags=re.IGNORECASE):
                line_number = content[: match.start()].count("\n") + 1
                snippet = lines[line_number - 1].strip() if line_number <= len(lines) else ""
                ai_fix = ai_service.generate_fix(rule["title"], rule["severity"], snippet)
                results.append(
                    {
                        "id": str(uuid.uuid4()),
                        "file_path": file_path,
                        "line_number": line_number,
                        "severity": rule["severity"],
                        "title": rule["title"],
                        "description": (
                            f"Pattern matched OWASP rule {rule['owasp']} "
                            f"and may expose the application to exploitation."
                        ),
                        "cwe": rule["cwe"],
                        "owasp": rule["owasp"],
                        "code_snippet": snippet,
                        "fix_suggestion": ai_fix["fix"],
                        "ai_confidence": ai_fix["confidence"],
                    }
                )

        for dangerous_call in dangerous_calls:
            snippet = dangerous_call
            ai_fix = ai_service.generate_fix(
                "Dangerous runtime call detected", "high", snippet
            )
            results.append(
                {
                    "id": str(uuid.uuid4()),
                    "file_path": file_path,
                    "line_number": 1,
                    "severity": "high",
                    "title": "Dangerous runtime call detected",
                    "description": (
                        f"Tree-sitter AST/regex analysis flagged '{dangerous_call}' "
                        "as a potentially unsafe execution primitive."
                    ),
                    "cwe": "CWE-242",
                    "owasp": "A03:2021 - Injection",
                    "code_snippet": snippet,
                    "fix_suggestion": ai_fix["fix"],
                    "ai_confidence": ai_fix["confidence"],
                }
            )

        return results

    @staticmethod
    def _aggregate_owasp(findings: list[dict]) -> list[OwaspSummary]:
        aggregate: dict[str, dict[str, int]] = {}
        for finding in findings:
            bucket = aggregate.setdefault(
                finding["owasp"], {"matched_rules": 0, "high_findings": 0}
            )
            bucket["matched_rules"] += 1
            if finding["severity"] in {"critical", "high"}:
                bucket["high_findings"] += 1
        return [
            OwaspSummary(
                category=category,
                matched_rules=stats["matched_rules"],
                high_findings=stats["high_findings"],
            )
            for category, stats in aggregate.items()
        ]


scanner_service = ScannerService()
