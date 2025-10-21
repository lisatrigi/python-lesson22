from pydantic import BaseModel , conint , constr
from typing import Optional

# class User(BaseModel):
#     id: int
#     name: str
#     age: int
#     email: str

# user = User(id=1, name="Lisa", age=15, email="lisa@gmail.com")
# print(user)

class User(BaseModel):
    id: int
    name: str
    age: Optional[int] = None
    email: Optional[str] = None

user1 = User(id=1, name="Lisa", age=23, email="lisa@gmail.com")
print(user1)

user2 = User(id=2, name="Darsej", email="darsej@gmail.com")
print(user2)

user3 = User(id=3, name="Suela")
print(user3)

class another_user(BaseModel):
    id:conint(gt=0) # <0
    name: constr(min_length=2, max_length=12)

valid_user = another_user(id=1, name="Lisa")
print(valid_user)

# valid_user1 = another_user(id=1, name="L")
# print(valid_user1) intentional error