from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.supabase_service import supabase_service

router = APIRouter(prefix="/api")

class NumberInput(BaseModel):
    value: int = Field(..., description="輸入的數字")

@router.post("/numbers")
async def create_number(data: NumberInput):
    try:
        result = supabase_service.insert_number(data.value)
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/numbers")
async def get_numbers():
    try:
        result = supabase_service.get_numbers()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/latest")
async def get_latest():
    try:
        result = supabase_service.get_latest()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
