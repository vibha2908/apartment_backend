from pydantic import BaseModel

# Request model for creating/updating an apartment
class ApartmentCreate(BaseModel):
    number: str

# Response model for returning apartment data
class Apartment(BaseModel):
    id: int
    number: str

    class Config:
        orm_mode = True  # tells Pydantic to read SQLAlchemy objects
