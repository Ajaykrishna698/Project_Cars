from pydantic import BaseModel

class CarCreate(BaseModel):
    Brand:str
    Model:str
    Year:int
    Fuel_type:str
    Color:str
    Transmission:str
    Engine:str
    Safety:str
    Price:int



class CarResponse(CarCreate):
    id:int

    class Config:
        orm_mode=True