from sqlalchemy import Integer,String,Column
from database import Base

class Cars(Base):
    __tablename__="cars"
    id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    Brand=Column(String(25))
    Model=Column(String(50))
    Year=Column(Integer)
    Fuel_type=Column(String(10))
    Color=Column(String(25))
    Transmission=Column(String(25))
    Engine=Column(String(15))
    Safety=Column(String(15))
    Price=Column(Integer)