from datetime import datetime

from pydantic import BaseModel, EmailStr, Field, HttpUrl


class UserBase(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=2, max_length=80)


class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserPublic(UserBase):
    id: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserPublic


class ScanRequest(BaseModel):
    repo_url: HttpUrl
    pr_number: int | None = Field(default=None, ge=1)
    branch: str | None = Field(default=None, min_length=1, max_length=80)


class FileFinding(BaseModel):
    id: str
    file_path: str
    line_number: int
    severity: str
    title: str
    description: str
    cwe: str
    owasp: str
    code_snippet: str
    fix_suggestion: str
    ai_confidence: float = Field(ge=0, le=1)


class OwaspSummary(BaseModel):
    category: str
    matched_rules: int
    high_findings: int


class RiskScoreBreakdown(BaseModel):
    base_score: float
    severity_weight: float
    dependency_weight: float
    history_weight: float
    final_score: float
    grade: str


class RepoScanResponse(BaseModel):
    repo: str
    owner: str
    pr_number: int | None
    scanned_at: datetime
    total_files: int
    findings: list[FileFinding]
    ai_summary: str
    owasp_summary: list[OwaspSummary]
    risk: RiskScoreBreakdown


class CVEItem(BaseModel):
    id: str
    description: str
    severity: str
    score: float | None = None
    vector: str | None = None
    published: str


class CVEDashboardResponse(BaseModel):
    fetched_at: str
    source: str
    items: list[CVEItem]
    severity_distribution: dict[str, int]
