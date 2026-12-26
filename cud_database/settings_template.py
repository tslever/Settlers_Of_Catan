from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    db_host: str = "localhost or another host (e.g., localhost)"
    db_name: str = "name of database (e.g., catan)"
    db_password: str = "database password (e.g., password)"
    db_username: str = "database username (e.g., user)"

    mysql_host: str = "localhost or another host (e.g., localhost)"
    mysql_password: str = "MySQL password (e.g., password)"
    mysql_username: str = "MySQL username (e.g., root)"


settings = Settings()