from pydantic import BaseModel

class SignUpDto(BaseModel):
    username: str
    password: str
    
class LoginDto(BaseModel):
    username: str
    password: str
    
class LoggedInUser(BaseModel):
    user_id: int
    
class SignupResponse(BaseModel):
    id: int
    username: str
    
class LoginResponse(BaseModel):
    access_token: str