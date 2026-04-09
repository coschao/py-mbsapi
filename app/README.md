
  # 🚀 FastAPI Awesome Boilerplate
  
  [![Python Version](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
  [![FastAPI](https://img.shields.io/badge/FastAPI-0.100.0+-05998b?logo=fastapi)](https://fastapi.tiangolo.com/)
  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
  
  현대적인 Python 백엔드 개발을 위한 고성능 FastAPI 프로젝트 템플릿입니다.
  확장 가능한 계층형 아키텍처와 Pydantic V2를 기반으로 설계되었습니다.
  
  ## ✨ 주요 기능 (Features)
  
  - **JWT 기반 인증**: OAuth2 Password flow를 통한 보안 구현.
  - **SQLAlchemy 2.0**: 비동기(Async) DB 처리를 지원하는 최신 ORM 패턴.
  - **Pydantic V2**: 강력하고 빠른 데이터 검증 및 직렬화.
  - **Alembic**: 데이터베이스 마이그레이션 관리.
  - **Docker 지원**: 개발 및 배포를 위한 Docker 컨테이너 구성.
  
  ## 🛠 기술 스택 (Tech Stack)
  
  - **Framework**: FastAPI
  - **Database**: PostgreSQL (SQLAlchemy + Alembic)
  - **Validation**: Pydantic
  - **Testing**: Pytest
  - **Environment**: Poetry (Dependency Management)
  
  ## 🏃 시작하기 (Getting Started)
  
  ### 1. 요구 사항
  - Python 3.9 이상
  - Docker (선택 사항)
  
  ### 2. 설치 및 실행 (Local)
  저장소 복제
  git clone https://github.com/your-username/fastapi-boilerplate.git
  cd fastapi-boilerplate

  가상환경 생성 및 의존성 설치 (pip 사용 시)
  python -m venv venv
  source venv/bin/activate  # Windows: venv\Scripts\activate
  pip install -r requirements.txt

  서버 실행
  uvicorn app.main:app --reload

  
  ### 3. Docker 사용 시
  docker-compose up -d

 
 ## 📖 API 문서 확인
 서버 실행 후 브라우저에서 아래 주소로 접속하여 대화형 API 문서를 확인할 수 있습니다.
 
 - **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
 - **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
 
 ## ⚙️ 환경 설정 (Environment Variables)
 `.env.example` 파일을 복사하여 `.env` 파일을 생성하고 필요한 값을 입력하세요.
  DATABASE_URL=postgresql+asyncpg://user:password@localhost/dbname
  SECRET_KEY=your-super-secret-key
  ACCESS_TOKEN_EXPIRE_MINUTES=30
 
 ## 🧪 테스트 실행
  pytest
 
 📂 프로젝트 구조
  app/
  ├── api/          # API 엔드포인트
  ├── core/         # 전역 설정 (Config, Security)
  ├── crud/         # DB 조작 로직
  ├── models/       # DB 테이블 정의
  ├── schemas/      # Pydantic 데이터 모델
  └── main.py       # 앱 진입점

 
 ## 📄 라이선스 (License)
 이 프로젝트는 MIT 라이선스를 따릅니다. 자세한 내용은 [LICENSE](LICENSE) 파일을 참조하세요.
