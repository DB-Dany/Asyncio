from pydantic_settings import BaseSettings


# Класс настроек проекта
# Автоматически читает значения из файла .env
class Settings(BaseSettings):
    # Строка подключения к PostgreSQL
    database_url: str

    class Config:
        env_file = ".env"


# Глобальный объект настроек
settings = Settings()