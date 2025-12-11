from jose import jwt,JWTError,ExpiredSignatureError
from datetime import datetime, timedelta
def Authorize(data):
    try:
        expire=datetime.utcnow()+ timedelta(minutes=30)
        payload={
            "sub":data.email,
            "exp":expire
        }
        token=jwt.encode(payload,secret_key="hello_world",algorithm=["HS256"])
        print(token)
        return token 
    except Exception as e:
        return {"error":str(e)}

def Protected(token):
    
    try:
        data=jwt.decode(token,secret_key="hello_world",algorithm=["HS256"])
        return data
  
    except ExpiredSignatureError:
        return {"error": "Token expired"}

    except JWTError:
        return {"error": "Invalid token"}

        