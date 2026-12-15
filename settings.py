from pathlib import PurePath, Path

from pydantic_settings import BaseSettings, SettingsConfigDict


path_env_file = str(PurePath(Path.cwd()) / '.env')
class Settings(BaseSettings):
  model_config = SettingsConfigDict(env_file=path_env_file, extra='ignore')

  POSTGRES_DRIVER: str
  POSTGRES_DB: str
  POSTGRES_USER: str
  POSTGRES_PASSWORD: str
  PORT_DB: int
  POSTGRES_IP: str

  JWT_SECRET: str
  ALGORITHM: str
  ACCESS_TOKEN_EXPIRE_TIME_IN_SECONDS: int
  REFRESH_TOKEN_EXPIRE_TIME_IN_SECONDS: int

  def get_db_url(self) -> str:
    return f'postgresql+{self.POSTGRES_DRIVER}://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_IP}:{self.PORT_DB}/{self.POSTGRES_DB}'

settings = Settings() # pyright: ignore[reportCallIssue]
