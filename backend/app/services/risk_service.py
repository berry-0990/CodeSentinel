from app.models.schemas import RiskScoreBreakdown


class RiskService:
    SEVERITY_POINTS = {"critical": 18, "high": 12, "medium": 7, "low": 3}

    def calculate(
        self, findings: list[dict], file_count: int, source: str
    ) -> RiskScoreBreakdown:
        severity_weight = 0.0
        for finding in findings:
            severity_weight += self.SEVERITY_POINTS.get(finding["severity"], 2)

        base_score = min(100.0, 20 + severity_weight)
        dependency_weight = 12.0 if source == "mock-fixture" else 7.0
        history_weight = 8.0 if any(f["severity"] == "critical" for f in findings) else 3.5
        normalization_bonus = max(0.0, 10.0 - (file_count * 0.2))

        final_score = max(
            0.0,
            min(100.0, base_score + dependency_weight + history_weight - normalization_bonus),
        )
        grade = self._grade(final_score)

        return RiskScoreBreakdown(
            base_score=round(base_score, 2),
            severity_weight=round(severity_weight, 2),
            dependency_weight=round(dependency_weight, 2),
            history_weight=round(history_weight, 2),
            final_score=round(final_score, 2),
            grade=grade,
        )

    @staticmethod
    def _grade(score: float) -> str:
        if score >= 85:
            return "F"
        if score >= 70:
            return "D"
        if score >= 55:
            return "C"
        if score >= 40:
            return "B"
        return "A"


risk_service = RiskService()
