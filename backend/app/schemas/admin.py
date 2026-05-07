from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class AdminBase(BaseModel):
    username: str = Field(..., max_length=50)

class AdminCreate(AdminBase):
    password: str = Field(..., min_length=6)

class AdminLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    username: str

class TokenData(BaseModel):
    username: Optional[str] = None