from fastapi import APIRouter
from services.user_services import protected_route
router=APIRouter()


@router.get("/")
def Protected():
    result=protected_route()
    return result

