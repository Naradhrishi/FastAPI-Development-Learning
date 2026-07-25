from sqlmodel import SQLModel, Field
from typing import Optional
from pydantic import EmailStr

# class User(SQLModel, table=True):
#     __tablename__ = "users"
#     id: int | None = Field(default = None, primary_key=True)
#     name: str = Field(nullable = False)
#     age: int = Field(nullable = False)
#     is_married: bool = Field(default = False)

# class UpdateUser(SQLModel):
#     name: Optional[str] = None
#     age: Optional[int] = None
#     is_married: Optional[bool] = None

class BaseUser(SQLModel):
    id: int = Field(default = None, primary_key=True)
    name: str
    email: EmailStr

class UserInput(BaseUser):
    password: str

class UserOut(BaseUser):
    pass

class UserInDB(BaseUser, table=True):
    __tablename__ = "users"
    hashed_password: str