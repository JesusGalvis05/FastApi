from pydantic import BaseModel

class UserBase(BaseModel):
    first_name: str
    last_name: str
    identification: str

class UserCreate(UserBase):
    pass  # mismo que UserBase

class UserUpdate(UserBase):
    pass  # se podría hacer opcional, depende de tu caso

class UserOut(UserBase):
    id: int

    class Config:
        orm_mode = True
