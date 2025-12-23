from typing import Annotated


from fastapi import FastAPI, Depends, HTTPException, Query
from sqlmodel import Field, Session, SQLModel, create_engine, select

# SQL model f9r car table means database table not just a model 

class Car(SQLModel, table = True): 
    id: int | None = Field(default=None, primary_key = True) ## can be int or none meaning auto increment
    brand: str = Field(index= True)
    model: str
    colour : str
    regNum : str
    modelYear : int
    price : float

sqlite_file_name = "cars.db"


app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}

# app.post for create
# app.get for read
# app.put for update
# app.delete for delete all the same