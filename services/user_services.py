from fastapi.responses import JSONResponse
from fastapi import HTTPException, Depends
from db.mongo import db
from bson import ObjectId
from config.Hasher import hashing,verify_password
from config.Authorization import Authorize
# from fastapi_jwt_auth import AuthJWT
from config.settings import Settings

@AuthJWT.load_config
def get_config():
    return Settings()


def protected_route(Authorize:AuthJWT=Depends()):
    try:
        Authorize.jwt_required()
    except:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    current_user_email = Authorize.get_jwt_subject()
    return{"email": current_user_email}

async def create_account(data):
    newd=await db["users"].find_one({"email":data.email})
    if newd:
        raise HTTPException(status_code=401,detail="User already exists")
    user=data.dict()
    user["password"]= hashing(user["password"])
    result=await db["users"].insert_one(user)
    newuser=await db["users"].find_one({"_id":ObjectId(result.inserted_id)})
    newuser["id"]=str(newuser["_id"])
    del newuser["_id"]
    return newuser

async def login_account(data):
    user=await db["users"].find_one({"email":data.email})
    if user:
        is_valid=verify_password(data.password,user["password"])
        if not is_valid:
            raise HTTPException(status_code=401,detail="Invalid password")

        token=await Authorize(data.email)
        # access_token=Authorize.create_access_token(subject=data.email)
        # refresh_token=Authorize.create_refresh_token(subject=data.email)    
        return JSONResponse(content={"message":"Login successful",
                                    "access_token":token,
                                    # "refresh_token":refresh_token
                                    },
                                    status_code=200)
    else:
        raise HTTPException(status_code=404,detail="User not found")
    

async def logout(Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()

    jti = Authorize.get_raw_jwt()["jti"]  # unique token ID
    await db["blacklist_tokens"].insert_one({
            "jti": jti,
            "created_at": datetime.utcnow()
        })

    return {"message": "Logout successful ✅ Token revoked"}
    
    

async def Get_All_Users():
    alluser= await db["users"].find({},{"_id":0,"password":0}).to_list(length=None)
    # print(alluser)
    # for i in range(len(alluser)):
    #     alluser[i]["id"]=str(alluser[i]["_id"])
    #     del alluser[i]["_id"]
    # print(alluser)
    return alluser

async def get_User(email:str):
    user=await db["users"].find_one({"email":email},{"_id":0,"password":0})
    print(user,email)
    if not user:
        raise HTTPException(status_code=404,detail="User not found")
    # user["id"]=str(user["_id"])
    # del user["_id"]
    return user 