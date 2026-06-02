from datetime import datetime, timedelta, timezone
from typing import Any

import httpx

from app.core.config import settings
from app.models.schemas import CVEDashboardResponse, CVEItem

NVD_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"


class CVEService:
    async def fetch_dashboard(self, keyword: str, days: int) -> CVEDashboardResponse:
        end_date = datetime.now(timezone.utc)
        start_date = end_date - timedelta(days=days)
        params = {
            "keywordSearch": keyword,
            "resultsPerPage": 12,
            "pubStartDate": start_date.isoformat().replace("+00:00", "Z"),
            "pubEndDate": end_date.isoformat().replace("+00:00", "Z"),
        }
        headers: dict[str, str] = {}
        if settings.NVD_API_KEY:
            headers["apiKey"] = settings.NVD_API_KEY

        # Keep default behavior local/demo-friendly unless explicitly enabled.
        if not settings.ENABLE_LIVE_CVE_FETCH:
            return self._to_dashboard(self._mock_items(), source="mock-fallback")

        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(NVD_URL, params=params, headers=headers)
                response.raise_for_status()
                payload = response.json()
            items = self._parse_nvd(payload)
            return self._to_dashboard(items, source="nvd-live")
        except Exception:
            return self._to_dashboard(self._mock_items(), source="mock-fallback")

    def _parse_nvd(self, payload: dict[str, Any]) -> list[CVEItem]:
        parsed: list[CVEItem] = []
        for entry in payload.get("vulnerabilities", []):
            cve = entry.get("cve", {})
            cve_id = cve.get("id", "UNKNOWN")
            descriptions = cve.get("descriptions", [])
            description = (
                next((d.get("value") for d in descriptions if d.get("lang") == "en"), "")
                or "No description available."
            )
            metrics = cve.get("metrics", {})
            cvss = None
            if metrics.get("cvssMetricV31"):
                cvss = metrics["cvssMetricV31"][0].get("cvssData", {})
            elif metrics.get("cvssMetricV30"):
                cvss = metrics["cvssMetricV30"][0].get("cvssData", {})

            severity = (cvss or {}).get("baseSeverity", "UNKNOWN")
            score = (cvss or {}).get("baseScore")
            vector = (cvss or {}).get("vectorString")
            published = cve.get("published", "")

            parsed.append(
                CVEItem(
                    id=cve_id,
                    description=description[:240],
                    severity=str(severity).lower(),
                    score=score,
                    vector=vector,
                    published=published,
                )
            )
        return parsed[:10] if parsed else self._mock_items()

    def _to_dashboard(self, items: list[CVEItem], source: str) -> CVEDashboardResponse:
        distribution: dict[str, int] = {
            "critical": 0,
            "high": 0,
            "medium": 0,
            "low": 0,
            "unknown": 0,
        }
        for item in items:
            key = item.severity if item.severity in distribution else "unknown"
            distribution[key] += 1

        return CVEDashboardResponse(
            fetched_at=datetime.now(timezone.utc).isoformat(),
            source=source,
            items=items,
            severity_distribution=distribution,
        )

    def _mock_items(self) -> list[CVEItem]:
        return [
            CVEItem(
                id="CVE-2026-1101",
                description="Command injection risk in webhook parser when input validation is bypassed.",
                severity="high",
                score=8.6,
                vector="CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H",
                published="2026-04-23T08:12:00.000Z",
            ),
            CVEItem(
                id="CVE-2026-0874",
                description="Token leakage due to verbose debug logging in CI action wrappers.",
                severity="medium",
                score=6.4,
                vector="CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:L/A:N",
                published="2026-03-19T13:05:00.000Z",
            ),
            CVEItem(
                id="CVE-2026-0459",
                description="Auth bypass in PR comment automation under crafted repository metadata.",
                severity="critical",
                score=9.8,
                vector="CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H",
                published="2026-02-08T09:41:00.000Z",
            ),
            CVEItem(
                id="CVE-2025-9921",
                description="Sensitive path disclosure from insufficient sanitization in archive export endpoint.",
                severity="low",
                score=3.8,
                vector="CVSS:3.1/AV:N/AC:H/PR:L/UI:R/S:U/C:L/I:N/A:N",
                published="2025-12-11T21:00:00.000Z",
            ),
        ]


cve_service = CVEService()
