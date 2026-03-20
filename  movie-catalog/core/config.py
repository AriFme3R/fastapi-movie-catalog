import logging
from pathlib import Path


BASE_DIR = Path(__name__).resolve().parent.parent
FILEPATH_TO_STORAGE = BASE_DIR / "movies.json"

LOG_FORMAT: str = (
    "[%(asctime)s.%(msecs)03d] %(module)10s:%(lineno)-3d %(levelname)-7s - %(message)s"
)
LOG_LEVEL = logging.INFO

REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0
REDIS_DB_TOKENS = 1
REDIS_DB_USERS = 2
REDIS_DB_MOVIES = 3

REDIS_NAME_SET_TOKENS = "tokens"
REDIS_NAME_HASH_MOVIES = "movies"
