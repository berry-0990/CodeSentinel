from typing import Any


class MockAISuggestionService:
    """
    Deterministic local AI-like suggestion service for demo scans.
    Keeps the prototype fully offline and avoids model/API token usage.
    """

    def __init__(self) -> None:
        self._chain = None

    def _mock_model(self, prompt_value: Any) -> dict[str, Any]:
        prompt_text = getattr(prompt_value, "text", str(prompt_value))
        severity = "medium"
        if "critical" in prompt_text.lower():
            severity = "critical"
        elif "high" in prompt_text.lower():
            severity = "high"
        elif "low" in prompt_text.lower():
            severity = "low"

        confidence = {
            "critical": 0.96,
            "high": 0.91,
            "medium": 0.85,
            "low": 0.78,
        }[severity]

        return {
            "fix": (
                "Replace unsafe dynamic behavior with validated allowlists, "
                "parameterized APIs, and explicit error handling."
            ),
            "confidence": confidence,
        }

    def generate_fix(self, title: str, severity: str, snippet: str) -> dict[str, Any]:
        return self._generate_fix_fallback(title, severity)

    def _generate_fix_fallback(self, title: str, severity: str) -> dict[str, Any]:
        """Pure Python fallback fix generator when LangChain is unavailable."""
        confidence = {
            "critical": 0.96,
            "high": 0.91,
            "medium": 0.85,
            "low": 0.78,
        }.get(severity, 0.80)
        return {
            "fix": (
                "Replace unsafe dynamic behavior with validated allowlists, "
                "parameterized APIs, and explicit error handling."
            ),
            "confidence": confidence,
        }

    def summarize_scan(self, findings: list[dict]) -> str:
        if not findings:
            return "No major vulnerabilities were detected in this scan window."

        high_risk = [f for f in findings if f["severity"] in {"critical", "high"}]
        dominant = findings[0]["owasp"] if findings else "General Security Hygiene"
        return (
            f"Detected {len(findings)} potential vulnerabilities with "
            f"{len(high_risk)} high-priority issues. Primary OWASP risk cluster: "
            f"{dominant}. Prioritize critical injection/auth findings first."
        )


ai_service = MockAISuggestionService()
