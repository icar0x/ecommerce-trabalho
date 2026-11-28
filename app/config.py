from uuid import UUID

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env', env_file_encoding='utf-8', extra='ignore')
    mongodb_uri: str = 'mongodb://localhost:27017'
    mongodb_database: str = 'ecommerce_esportivo'
    redis_url: str = 'redis://localhost:6379/0'
    supabase_url: str = ''
    supabase_key: str = ''
    supabase_service_role_key: SecretStr = SecretStr('')
    admin_user_ids: str = ''
    cookie_secure: bool = False
    loja_nome: str = 'Impulso'
    gemini_api_key: SecretStr = SecretStr('')
    gemini_model: str = Field(default='gemini-3.5-flash', pattern=r'^gemini-[a-z0-9.-]+$')

    @field_validator('admin_user_ids')
    @classmethod
    def validate_admins(cls, value):
        return ','.join(str(UUID(item.strip())) for item in value.split(',') if item.strip())

    @property
    def admins(self):
        return set(self.admin_user_ids.split(',')) - {''}
