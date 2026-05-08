from pydantic import BaseModel

class Items(BaseModel):
    number: int
    name: str
    description: str
