from pydantic import BaseModel, EmailStr

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    expiri_date: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str