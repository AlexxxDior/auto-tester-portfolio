from pydantic import BaseModel, Field, EmailStr


class User(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=20, pattern=r"^[!-~]+$")

