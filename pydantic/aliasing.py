from pydantic import BaseModel, Field


#different name model can use

class Package(BaseModel):
    weight: float = Field(alias="pkg_weight_kg")
    destination: str = Field(alias="pkg_Dest")
    is_fragile: bool = Field(alias="pkg_is_fragile")

data = {
    "pkg_weight_kg":4.85,
    "pkg_Dest":"India",
    "pkg_is_fragile":True    

}
#kind of creating mapping between input variable andprogram variable

p1 = Package(**data)
print(p1.destination)

print(p1.model_dump(by_alias=True))

##################################

class Student(BaseModel):
    email: str = Field(
        validation_alias="student_email", #accepts this as inpput
        serialization_alias="studentEmail" #outputs his name
    ),
    name: str = Field(min_length=1, max_length=50),   #we an validate the numerical fields
    age: int = Field(gt=0)
    remarks: str = Field(default=None, max_length=200)


incoming_data = {
    "student_email": "hi@daps.com" ,  #is the variable name is not same as validation alias it will thrown an error
    "name": "Dhinesh",
    "age":2,
    "remarks":"good"
}


s1 = Student(**incoming_data)
print(s1.email)

print(s1.model_dump())
print(s1.model_dump(by_alias=True))