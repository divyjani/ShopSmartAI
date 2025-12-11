from fastapi import APIRouter
from services.user_services import protected_route

router=APIRouter()

@router.get("/")
def Welcome():
    return{"message":"Welcome user"}