import re
from typing import Any

OWASP_RULES = [
    {
        "title": "Unsanitized dynamic execution",
        "owasp": "A03:2021 - Injection",
        "cwe": "CWE-94",
        "severity": "critical",
        "pattern": r"\b(eval|exec)\(",
    },
    {
        "title": "Raw SQL string concatenation",
        "owasp": "A03:2021 - Injection",
        "cwe": "CWE-89",
        "severity": "high",
        "pattern": r"(SELECT|INSERT|UPDATE|DELETE).*(\+|\%|\{)",
    },
    {
        "title": "Weak hashing algorithm in authentication flow",
        "owasp": "A02:2021 - Cryptographic Failures",
        "cwe": "CWE-327",
        "severity": "high",
        "pattern": r"\b(md5|sha1)\b",
    },
    {
        "title": "TLS verification disabled",
        "owasp": "A05:2021 - Security Misconfiguration",
        "cwe": "CWE-295",
        "severity": "high",
        "pattern": r"verify\s*=\s*False",
    },
    {
        "title": "Hardcoded credential-like token",
        "owasp": "A07:2021 - Identification and Authentication Failures",
        "cwe": "CWE-798",
        "severity": "medium",
        "pattern": r"(password|api_key|secret)\s*=\s*[\"'][^\"']{6,}[\"']",
    },
    {
        "title": "Debug mode enabled in runtime configuration",
        "owasp": "A05:2021 - Security Misconfiguration",
        "cwe": "CWE-489",
        "severity": "medium",
        "pattern": r"debug\s*=\s*True",
    },
    {
        "title": "Potential insecure deserialization",
        "owasp": "A08:2021 - Software and Data Integrity Failures",
        "cwe": "CWE-502",
        "severity": "high",
        "pattern": r"\b(pickle\.loads|yaml\.load\()",
    },
]


class OWASPScanner:
    """Regex-based OWASP Top 10 rule scanner for code patterns."""

    def scan(self, content: str) -> list[dict[str, Any]]:
        findings = []
        for rule in OWASP_RULES:
            matches = re.finditer(rule["pattern"], content, re.IGNORECASE)
            for match in matches:
                findings.append(
                    {
                        "title": rule["title"],
                        "owasp": rule["owasp"],
                        "cwe": rule["cwe"],
                        "severity": rule["severity"],
                        "line_snippet": content[max(0, match.start() - 40) : match.end() + 40],
                    }
                )
        return findings


owasp_scanner = OWASPScanner()
