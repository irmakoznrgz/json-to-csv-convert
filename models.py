from pydantic import BaseModel

class Customer(BaseModel):
    id: int
    name_surname: str
    email: str
    gender: str
    activity_status: bool