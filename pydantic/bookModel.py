from pydantic import BaseModel, Field

class BookModel(BaseModel):
    title: str = Field(min_length=1, max_length=100),
    author: str 
    isbn: str= Field(default=None)
    price: int= Field(gt=1, le=1000)
    in_stock: bool = Field(default=True)

data = {
    "title":"fetquest",
    "author":"Dhinesh",
    "isbn":"isbn01110",
    "price":1000,
    "in_stock":True

}

b1 = BookModel(**data)