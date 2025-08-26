from pydantic import BaseModel, ConfigDict
from typing import Optional

class UserIn(BaseModel):
    first_name: str
    last_name:str
    middle_name: Optional[str] = None
    email: str
    password: str

class User(UserIn):
    model_config = ConfigDict(from_attributes=True)

    id: Optional[int] = None

class UserLogin(BaseModel):
    email: str
    password: str
    id: Optional[int] = None
