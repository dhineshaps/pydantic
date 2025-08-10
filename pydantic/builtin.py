from pydantic import BaseModel, EmailStr, HttpUrl, PositiveInt
from typing import List, Optional

class hobby(BaseModel):
    title: str
    duration_minutes: int
    is_valuble: bool

class Contact(BaseModel):
    email: EmailStr
    website: HttpUrl
    followers: PositiveInt
    hobby: List[hobby]

good = Contact(email="Daps@fetquest.com", website="http://fetquest.com", followers=1,
               hobby=[{"title":"playing","duration_minutes":50,"is_valuble":True},
                      {"title":"markeys","duration_minutes":50,"is_valuble":True}]
               )
print(good.hobby)

class FamilyTree(BaseModel):
    name: str
    children: Optional[List["FamilyTree"]] = None  # Use string for forward reference

FamilyTree.model_rebuild() # This tells Pydantic to fully build the model after the whole class is defined

data = {
    "name": "root",
    "children": [
        {
            "name": "child_1",
            "children": [
                {"name": "grandchild_1"},
                {"name": "grandchild_2"}
            ]
        },
        {"name": "child_2",
         "children": [{"name": "grandchild_3"}]}
    ]
}

tree = FamilyTree(**data)
print(tree.model_dump())