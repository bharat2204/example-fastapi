from pydantic_settings import BaseSettings
import os
from dotenv import load_dotenv
load_dotenv()

class Settings(BaseSettings):
   #database_hostname : str = "localhost"
   #database_port: str = "5432"
   #database_password : str = "%40RashiM2112"
   #database_name: str = "fastapi"
   #database_username: str = "postgres"
   secret_key: str = "mysecret"
   algorithm: str = "HS256"
   access_token_expire_minutes: int = 30
   SQLALCHEMY_DATABASE_URL: str 
  
   class Config:
      env_file =  ".env"

settings = Settings()

