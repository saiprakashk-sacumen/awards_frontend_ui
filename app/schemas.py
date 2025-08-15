
from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    emailid: EmailStr
    password: str = Field(..., min_length=6, max_length=128)
    role: str = Field("user")

class UserLogin(BaseModel):
    emailid: EmailStr
    password: str = Field(..., min_length=6, max_length=128)

class UserOut(BaseModel):
    id: int
    name: str
    emailid: EmailStr
    role: str

    class Config:
        from_attributes = True
