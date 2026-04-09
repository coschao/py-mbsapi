from fastapi import APIRouter

router = APIRouter()

@router.post("/health")
def read_health():
    return {"status": "healthy"}

@router.post("/ssg-crm-token")
def read_ssg_crm_token():
    return {"token": "example_token"}