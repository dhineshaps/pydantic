from pydantic import BaseModel, Field #to enforce type hints at runtime


class User(BaseModel):
    name: str
    age: int
    is_active: bool

class Student(BaseModel):
    name: str = Field(description="The User's full name", default="Dhinesh")  #by taking the deafiult value
    #field is useful whenm using the agent, so underlying LLM understand what the field is for
    age: int = 17  #it will consider it as default value
    is_active: bool


user1 = User(name="Bob", age=21, is_active=True)
print(user1)
print(user1.model_dump())

stud1 = Student(name="Bob", is_active=True)
print(stud1)
print(stud1.model_dump())

#pydantic automatically convert "25" as 25 int

stud2 = Student(is_active=True)
print(stud2.model_dump())

class FlawUser(BaseModel):
    age: int = Field(default="ten", validate_default=True) #even it is int but it won't create the error so we need to use force validation

f1 = FlawUser()
print(f1.age)
print(type(f1.age))