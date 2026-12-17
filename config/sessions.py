from secrets import token_urlsafe
from time import monotonic
from threading import Lock


SESSION_TIMEOUT = 3600


class SessionStore:

    def __init__(self):
        self.sessions: dict[str, tuple[int, float]] = {}
        self.lock = Lock()

    def create(self, user_id: int) -> str:
        token = token_urlsafe(32)

        with self.lock:
            self.sessions[token] = (
                user_id,
                monotonic() + SESSION_TIMEOUT
            )

        return token

    def get_user_id(self, token: str) -> int | None:
        with self.lock:
            session = self.sessions.get(token)

            if session is None:
                return None

            user_id, expires_at = session

            if monotonic() >= expires_at:
                self.sessions.pop(token, None)
                return None

            return user_id

    def delete(self, token: str):
        with self.lock:
            self.sessions.pop(token, None)


session_store = SessionStore()