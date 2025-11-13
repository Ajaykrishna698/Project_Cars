from fastapi import FastAPI,Depends,HTTPException
from models import Cars
from database import engine,SessionLocal,Base
from sqlalchemy.orm import Session
from schemas import CarCreate,CarResponse

Base.metadata.create_all(bind=engine)
app=FastAPI()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/cars",response_model=CarResponse)
def create_cars(car:CarCreate,db:Session=Depends(get_db)):
    new_car=Cars(
        Brand=car.Brand,
        Model=car.Model,
        Year=car.Year,
        Fuel_type=car.Fuel_type,
        Color=car.Color,
        Transmission=car.Transmission,
        Engine=car.Engine,
        Price=car.Price,
        Safety=car.Safety
    )
    db.add(new_car)
    db.commit()
    db.refresh(new_car)
    return new_car

@app.get("/cars")
def show_cars(db:Session=Depends(get_db)):
    car=db.query(Cars).all()
    return car

@app.put("/cars/{car_id}")
def update_cars(car_id:int,update_car:CarCreate,db:Session=Depends(get_db)):
    car=db.query(Cars).filter(Cars.id==car_id).first()
    if not car:
        raise HTTPException(status_code=404,detail="Car not found")
    car.Brand=update_car.Brand
    car.Model=update_car.Model
    car.Year=update_car.Year
    car.Fuel_type=update_car.Fuel_type
    car.Color=update_car.Color
    car.Transmission=update_car.Transmission
    car.Engine=update_car.Engine
    car.Price=update_car.Price
    car.Safety=update_car.Safety

    db.commit()
    db.refresh(car)
    return car

@app.delete("/cars/{car_id}")
def delete_car(car_id:int,db:Session=Depends(get_db)):
    car=db.query(Cars).filter(Cars.id==car_id).first()
    if not car:
        raise HTTPException(status_code=404,detail="Car not found")

    db.delete(car)
    db.commit()

@app.get("/users/{car_id}")
def show_car_by_id(car_id:int,db:Session=Depends(get_db)):
    car=db.query(Cars).filter(Cars.id==car_id).first()
    if not car:
        raise HTTPException(status_code=404,detail="Car not found")
    return car
    