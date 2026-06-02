import random
import uuid
from typing import List, Dict

from app.services.ai_service import ai_service
from app.services.owasp_rules import OWASP_RULES

# Mapping of repository keywords to relevant OWASP rule indices
REPO_TYPE_RULE_MAP = {
    "node": [0, 1, 2, 3, 4, 5, 6],
    "js": [0, 1, 2, 3, 4, 5, 6],
    "react": [0, 1, 2, 3, 4, 5, 6],
    "python": [0, 4, 5, 6],
    "ml": [4, 6],
    "devops": [4, 5],
    "docker": [4, 5],
    "k8s": [4, 5],
    "kubernetes": [4, 5],
}

def _select_rules(repo_name: str) -> List[Dict]:
    """Select a subset of OWASP rules based on repository name."""
    lowered = repo_name.lower()
    selected_indices: List[int] = []
    for keyword, indices in REPO_TYPE_RULE_MAP.items():
        if keyword in lowered:
            selected_indices.extend(indices)
    # De‑duplicate while preserving order
    selected_indices = list(dict.fromkeys(selected_indices))
    # Fallback to a random small sample if nothing matched
    if not selected_indices:
        selected_indices = random.sample(range(len(OWASP_RULES)), k=min(3, len(OWASP_RULES)))
    return [OWASP_RULES[i] for i in selected_indices]

def generate_findings(repo_name: str, file_count: int) -> List[Dict]:
    """Generate synthetic findings for a mock repository.

    The number of findings scales with the number of files and includes a small
    random factor to avoid identical outputs across runs. The randomness is
    seeded deterministically from the repository name so the same repo always
    yields the same demo results.
    """
    # Deterministic seed based on repo name ensures consistent output per repo
    seed = hash(repo_name) & 0xffffffff
    random.seed(seed)

    base_findings = random.randint(5, 12)
    max_findings = min(base_findings + file_count // 2, 30)
    rules = _select_rules(repo_name)

    findings: List[Dict] = []
    for _ in range(max_findings):
        rule = random.choice(rules)
        line_number = random.randint(1, 200)
        snippet = f"{rule['title'].split()[0].lower()}_example()"
        ai_fix = ai_service.generate_fix(rule["title"], rule["severity"], snippet)
        findings.append(
            {
                "id": str(uuid.uuid4()),
                "file_path": f"src/{repo_name.replace('-', '_')}_module.{random.choice(['py', 'js', 'ts'])}",
                "line_number": line_number,
                "severity": rule["severity"],
                "title": rule["title"],
                "description": f"Pattern matched OWASP rule {rule['owasp']} – simulated vulnerability.",
                "cwe": rule["cwe"],
                "owasp": rule["owasp"],
                "code_snippet": snippet,
                "fix_suggestion": ai_fix["fix"],
                "ai_confidence": ai_fix["confidence"],
            }
        )
    return findings
