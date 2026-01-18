from pydantic import BaseModel, EmailStr

# Schema để nhận dữ liệu khi tạo mới bản ghi (Request)
class UserCreate(BaseModel):
    email: EmailStr
    password: str

# Response
class UserResponse(BaseModel):
    id: int
    email: str
    is_active: bool

    class Config:
        from_atributes = True #Cho phép đọc từ ORM object

