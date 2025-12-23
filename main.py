import os
from dotnenv import load_dotenv
load_dotenv()

from typing import Annotated
from typing import Optional

from fastapi import FastAPI, Depends, HTTPException, Query
from sqlmodel import Field, Session, SQLModel, create_engine, select

# SQL model f9r car table means database table not just a model 

class Car(SQLModel, table = True): 
    id: Optional[int] = Field(default=None, primary_key = True) ## can be int or none meaning auto increment
    brand: str = Field(index= True)
    model: str
    colour : str
    regNum : str
    modelYear : int
    price : float

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./cars.db")
engine = create_engine(DATABASE_URL)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)] ## session stores the objects in memory



app = FastAPI()

## create the database and tables on startup
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.post("/cars/") # POST endpoint
def create_car(car: Car, session: SessionDep) -> Car: ## takes car obj from req body and get db session
    session.add(car) # adds car to session(json) in memry
    session.commit() #  saves to db
    session.refresh(car) ## auto gen ud from db 
    return car # return car obj as response

@app.get("/cars/") ## GET endpoint 100 cars max
def read_cars(
    session: SessionDep,
    offset: int = 0, ## skip 0 cars by default
    limit: Annotated[int, Query(le=100)] = 100 
) -> list[Car]:
    cars = session.exec(select(Car).offset(offset).limit(limit)).all() ## GET /cars/?offset=0&limit=10 // get first 10 cars
    return cars

## read one car by id 
@app.get("/cars/{car_id}")
def read_car(
    car_id:int,
    session: SessionDep) -> Car:
    car = session.get(Car, car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    return car

@app.delete("/cars/{car_id}") ## DELETE endpoint
def delete_car(
    car_id: int,
    session: SessionDep):
    car = session.get(Car,car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    session.delete(car)
    session.commit()
    return {"ok": True}


    




# app.post for create
# app.get for read
# app.put for update
# app.delete for delete all the same