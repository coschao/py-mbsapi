import json
import time
import uvicorn
from fastapi import Depends, FastAPI, Header, Request, HTTPException
from fastapi.responses import HTMLResponse
from pathlib import Path
from authlib.jose import JsonWebKey

from app.api.v1.routers import api_router
from app.services.comonm_service import retrieve_current_time
from app.api.v1.endpoints.sys import x_intercept

#app = FastAPI()
app = FastAPI(
    title="LAAM API",
    description="API 설명",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    debug=True
)

app.include_router(api_router)

@app.get("/", response_class=HTMLResponse)
def index():
    #return {"message": "Hello, fastapi !"}
    return "<h1>API is alive!</h1>"

@app.get("/health")
def health_check():
    return retrieve_current_time()

@app.get("/x-health")
def xhealth_check(token: str = Depends(x_intercept)):
    info = retrieve_current_time()
    info["token"] = token
    return info

@app.get("/.well-known/jwks.json")
def get_jwks():
    jwks = None
    jwksfile = Path('jwks.json')
    if jwksfile.is_file():
        with open('jwks.json', 'r') as f:
            jwks = json.load(f)
        print(f"Loaded JWKS from file: {jwks}")
    else:
        print(f"{jwksfile} not found. Generating JWKS from public.pem...")
        with open('.\\public.pem', 'rb') as f:
            pem_data = f.read()

        # PEM 데이터를 JWK로 변환
        key = JsonWebKey.import_key(pem_data, {'kty': 'RSA', 'use': 'sig', 'alg': 'RS256'})
        jwks = {
            "keys": [
                key.as_dict()
            ]
        }
        with open('jwks.json', 'w') as f:
            json.dump(jwks, f, indent=2)
            print(f"Saved JWKS to file: {jwks}")
    return jwks


# List of paths to exclude
EXCLUDED_FILTER_PATHS = ["/docs", "/openapi.json", "/login"]

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    client_ip = request.client.host if request.client else None
    print(f"[middleware] Incoming request: {request.method} {request.url.path} from {client_ip}")
    if request.url.path in EXCLUDED_FILTER_PATHS:
        print(f"[middleware#excluded] {request.url.path} is excluded from middleware processing.")
        return await call_next(request)

    # [pre-process]
    start_time = time.time()
    print(f"[middleware#pre-proc] start_time : {start_time}")

    # BL 핸들러 실행
    response = await call_next(request)

    # [post-process]
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    print(f"[middleware#post-proc] process_time : {process_time}")
    return response


if __name__ == "__main__":
    #
    # 
    #
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)