from pydantic import BaseModel

class Create_Account(BaseModel):
    Fullname:str
    email:str
    password:str

class User_Response(BaseModel):
    message:str
    Fullname:str
    email:str
    password:str

    

class Login_Account(BaseModel):
    email:str
    password:str
