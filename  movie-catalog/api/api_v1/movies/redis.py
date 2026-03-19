import secrets

from redis import Redis
from core import config

from abc import ABC, abstractmethod


class AbstractTokensHelper(ABC):

    @abstractmethod
    def token_exists(self, api_token: str) -> bool:
        pass

    @abstractmethod
    def add_token(self, api_token: str) -> None:
        pass

    @classmethod
    def generate_token(cls) -> str:
        return secrets.token_urlsafe(16)

    def generate_and_save_token(self) -> str:
        token = self.generate_token()
        self.add_token(token)
        return token


class RedisTokensHelper(AbstractTokensHelper):
    def __init__(
        self,
        host: str,
        port: int,
        db: int,
        tokens_set_name: str,
    ):
        self.redis = Redis(
            host=host,
            port=port,
            db=db,
            decode_responses=True,
        )
        self.tokens_set_name = tokens_set_name

    def token_exists(self, api_token: str) -> bool:
        return bool(
            self.redis.sismember(
                self.tokens_set_name,
                api_token,
            )
        )

    def add_token(self, api_token: str) -> None:
        self.redis.sadd(
            self.tokens_set_name,
            api_token,
        )


redis_tokens = RedisTokensHelper(
    host=config.REDIS_HOST,
    port=config.REDIS_PORT,
    db=config.REDIS_DB_TOKENS,
    tokens_set_name=config.REDIS_NAME_SET_TOKENS,
)
