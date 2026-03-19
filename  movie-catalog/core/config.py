import logging
from pathlib import Path


BASE_DIR = Path(__name__).resolve().parent.parent
FILEPATH_TO_STORAGE = BASE_DIR / "movies.json"

LOG_FORMAT: str = (
    "[%(asctime)s.%(msecs)03d] %(module)10s:%(lineno)-3d %(levelname)-7s - %(message)s"
)
LOG_LEVEL = logging.INFO

API_TOKENS = frozenset(
    {
        "8GSeoCMGFEb3uPncCJwSVg",
        "v3Yu4KJJ9wpNRKX76j9wcQ",
    }
)

USERS: dict[str, str] = {
    "admin": "admin",
    "bob": "12345",
}
