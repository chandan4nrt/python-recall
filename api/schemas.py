from pydantic import BaseModel, ConfigDict


class StudentCreate(BaseModel):
    name: str
    age: int
    marks: float


class StudentResponse(StudentCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)