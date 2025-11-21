# app/schemas.py
from pydantic import BaseModel

# For registration / login
class UserCreate(BaseModel):
    email: str
    password: str

# Response to client (hide password)
class UserResponse(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True  # Pydantic v2 replacement for orm_mode

# JWT token response
class Token(BaseModel):
    accessToken: str
