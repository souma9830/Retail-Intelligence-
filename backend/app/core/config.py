from pydantic_settings import BaseSettings,SettingsConfigDict # load config value from env
class Setting(BaseSettings):
    DB_HOST:str="localhost"
    DB_PORT:int=5432
    DB_NAME:str="retail_intelligence"
    DB_USER:str="retail_app"
    DB_PASSWORD:str

    model_config=SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings=Setting()
