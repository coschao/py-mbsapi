# app/db/session.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from app.core.config import settings

# 1. SQLAlchemy 엔진 생성
# 오라클은 대소문자 구분이 엄격할 수 있으므로 관련 옵션을 체크
engine = create_engine(
    settings.DATABASE_URL,
    echo=True,              # SQL 실행 로그 출력 (개발 단계에서 유용)
    pool_pre_ping=True,     # 연결 유효성 자동 체크 (오라클 연결 끊김 방지)
    pool_size=5,            # 커넥션 풀 크기
    max_overflow=5          # 최대 초과 커넥션 수
)

# 2. 세션 생성기
# autocommit=False: 명시적으로 커밋을 호출해야 DB에 반영됨
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 3. FastAPI 의존성 주입을 위한 DB 세션 함수
def get_db():
    """
    FastAPI 엔드포인트에서 'db: Session = Depends(get_db)' 형태로 사용합니다.
    사용이 끝나면 자동으로 세션을 닫아줍니다.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()