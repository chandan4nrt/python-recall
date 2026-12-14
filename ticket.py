from pydantic import BaseModel

class Ticket(BaseModel):
    title: str
    priority: str = "LOW"
    college_id: int

t1 = Ticket(title="wrong name in hall tiket", priority="HIGH", college_id=1)

print(t1)

t2 = Ticket(title="'12'31", priority="MEDIUM", college_id=1)
print(t2)

