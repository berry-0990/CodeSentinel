import json
import threading
import uuid
from pathlib import Path

from app.core.security import hash_password, verify_password
from app.models.schemas import UserCreate, UserPublic

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "users.json"


class AuthService:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._users: dict[str, dict] = {}
        self._load_users()

    def _load_users(self) -> None:
        DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        if DATA_PATH.exists():
            with DATA_PATH.open("r", encoding="utf-8") as handle:
                raw_users = json.load(handle)
            self._users = {user["email"]: user for user in raw_users}
            return

        default_user = {
            "id": str(uuid.uuid4()),
            "email": "admin@codesentinel.dev",
            "full_name": "CodeSentinel Admin",
            "hashed_password": hash_password("Sentinel@123"),
        }
        self._users[default_user["email"]] = default_user
        self._persist()

    def _persist(self) -> None:
        with DATA_PATH.open("w", encoding="utf-8") as handle:
            json.dump(list(self._users.values()), handle, indent=2)

    def get_user_by_email(self, email: str) -> UserPublic | None:
        user = self._users.get(email)
        if not user:
            return None
        return UserPublic(id=user["id"], email=user["email"], full_name=user["full_name"])

    def register_user(self, payload: UserCreate) -> UserPublic:
        with self._lock:
            user = {
                "id": str(uuid.uuid4()),
                "email": payload.email,
                "full_name": payload.full_name,
                "hashed_password": hash_password(payload.password),
            }
            self._users[payload.email] = user
            self._persist()
            return UserPublic(id=user["id"], email=user["email"], full_name=user["full_name"])

    def authenticate(self, email: str, password: str) -> UserPublic | None:
        user = self._users.get(email)
        if not user:
            return None
        if not verify_password(password, user["hashed_password"]):
            return None
        return UserPublic(id=user["id"], email=user["email"], full_name=user["full_name"])


auth_service = AuthService()
