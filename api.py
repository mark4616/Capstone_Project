from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

from database import CountryDatabaseManager

db = CountryDatabaseManager()


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.create_table()
    yield


app = FastAPI(title="Country Data API", lifespan=lifespan)


class CountryIn(BaseModel):
    name: str
    capital: str
    population: int
    area: float


class CountryUpdate(BaseModel):
    capital: Optional[str] = None
    population: Optional[int] = None
    area: Optional[float] = None


@app.get("/countries")
def list_countries() -> list[dict]:
    return db.read_all()


@app.get("/countries/{country_name}")
def get_country(country_name: str) -> dict:
    country = db.read_one(country_name)
    if country is None:
        raise HTTPException(status_code=404, detail="Country not found")
    return country


@app.post("/countries", status_code=status.HTTP_201_CREATED)
def create_country(country: CountryIn) -> dict:
    if db.read_one(country.name) is not None:
        raise HTTPException(status_code=409, detail="Country already exists")
    db.create(country.model_dump())
    return country.model_dump()


@app.put("/countries/{country_name}")
def update_country(country_name: str, changes: CountryUpdate) -> dict:
    if not db.update(country_name, changes.model_dump(exclude_none=True)):
        raise HTTPException(status_code=404, detail="Country not found")
    return db.read_one(country_name)


@app.delete("/countries/{country_name}", status_code=status.HTTP_204_NO_CONTENT)
def delete_country(country_name: str) -> None:
    if not db.delete(country_name):
        raise HTTPException(status_code=404, detail="Country not found")
