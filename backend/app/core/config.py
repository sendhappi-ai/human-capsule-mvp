from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Human Capsule API"
    debug: bool = True
    database_url: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/human_capsule"

    jwt_secret_key: str = "CHANGE_ME_IN_ENV"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24

    aws_access_key_id: str = "AWS_KEY_PLACEHOLDER"
    aws_secret_access_key: str = "AWS_SECRET_PLACEHOLDER"
    aws_region: str = "us-east-1"
    s3_bucket_name: str = "human-capsule-media"

    openai_api_key: str = "OPENAI_API_KEY_PLACEHOLDER"
    huggingface_api_key: str = "HF_API_KEY_PLACEHOLDER"
    elevenlabs_api_key: str = "ELEVENLABS_KEY_PLACEHOLDER"

    frontend_origin: str = "http://localhost:5173"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()
