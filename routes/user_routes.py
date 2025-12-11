from fastapi import APIRouter
from services.user_services import create_account
from schemas.user_schema import Create_Account, User_Response,Login_Account
from services.user_services import login_account,Get_All_Users,get_User,logout

router=APIRouter()


@router.get("/welcome")
def welcome():
    return{"message":"Welcome user"}

@router.post("/create-account")
async def Create_User(data:Create_Account):
    result=await create_account(data)
    return {"message":"User created successfully","data":result}

@router.post("/login-account")
async def Login_User(data:Login_Account):
    result = await login_account(data)
    return {"message": "Login successful", "data": result}

@router.get("/get-user/{email}")
async def Get_User(email:str):
    result= await get_User(email)
    return {"message":"Get a particular user","data":result}            

@router.get("/get-all-users")
async def Get_All():
    user= await Get_All_Users()
    # print(user)
    return {"message":"Get all users ","data":user}

@router.get("/logout")
def Logout():
    user=logout()
    return {"message":"User logged out successfully","data":user}

