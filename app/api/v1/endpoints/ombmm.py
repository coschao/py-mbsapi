from fastapi import APIRouter
from pydantic import BaseModel
from app.services.ombmm_service import retrieve_members

router = APIRouter()

class InParam(BaseModel):
    type: str | None = None
    value: str | None = None

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None



@router.post("/API_OPEN_ZD_001")
def read_API_OPEN_ZD_001(InParam: InParam):
    print(f"[회원조회c] (파라미터) type: {InParam.type}, value: {InParam.value}")
    return retrieve_members(InParam.type, InParam.value)

@router.post("/API_OPEN_ZD_002")
def read_API_OPEN_ZD_002():
    return [{"id": 1, "name": "nguri"}, {"id": 2, "name": "cat"}]
