#to validate multiple fields together
#to perfrom logic that involves the whole model
#run code before oe after normal field validation

from pydantic import BaseModel, Field, model_validator


class Events(BaseModel):
    name: str
    start_hour: int
    end_hour: int

    @model_validator(mode='after') #use a decorator
    def check_time(self):
        if self.end_hour <= self.start_hour:
            raise ValueError("End hour must be grater than satrt hour")
        

eve1 = Events(name="Dhinesh",start_hour=10,end_hour=11)