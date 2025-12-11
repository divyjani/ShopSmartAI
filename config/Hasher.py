import bcrypt

def hashing(password:str)->str:
    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt())
    return hashed_password

def verify_password(hashed_pass:str,plain_pass:str)->bool:
    is_valid=bcrypt.checkpw(hashed_pass.encode("utf-8"),plain_pass)
    return is_valid