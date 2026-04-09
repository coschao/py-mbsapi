# app/core/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # 오라클 접속 정보 (Thin 모드 기준)
    DB_USER: str = os.getenv("DB_USER", "US_MBSMGR")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "tlstprP1!")
    DB_HOST: str = os.getenv("DB_HOST", "10.105.16.76")
    DB_PORT: str = os.getenv("DB_PORT", "1521")
    DB_SERVICE: str = os.getenv("DB_SERVICE", "CRM") # 서비스 이름 (또는 SID)

    # SQLAlchemy URL (python-oracledb 드라이버 사용)
    DATABASE_URL: str = f"oracle+oracledb://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/?service_name={DB_SERVICE}"

settings = Settings()