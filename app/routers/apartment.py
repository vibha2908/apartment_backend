from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas
from app.database import get_db

router = APIRouter(
    prefix="/apartments",
    tags=["apartments"]
)

# Create apartment
@router.post("/", response_model=schemas.Apartment)
def add_apartment(apartment: schemas.ApartmentCreate, db: Session = Depends(get_db)):
    return crud.create_apartment(db, apartment)

# List apartments
@router.get("/", response_model=list[schemas.Apartment])
def list_apartments(db: Session = Depends(get_db)):
    return crud.get_apartments(db)

# Get apartment by ID
@router.get("/{apartment_id}", response_model=schemas.Apartment)
def get_apartment(apartment_id: int, db: Session = Depends(get_db)):
    apt = crud.get_apartment(db, apartment_id)
    if not apt:
        raise HTTPException(status_code=404, detail="Apartment not found")
    return apt

# Update apartment
@router.put("/{apartment_id}", response_model=schemas.Apartment)
def update_apartment_endpoint(apartment_id: int, apartment: schemas.ApartmentCreate, db: Session = Depends(get_db)):
    updated = crud.update_apartment(db, apartment_id, apartment.number)
    if not updated:
        raise HTTPException(status_code=404, detail="Apartment not found")
    return updated

# Delete apartment
@router.delete("/{apartment_id}")
def delete_apartment_endpoint(apartment_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_apartment(db, apartment_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Apartment not found")
    return {"detail": "Apartment deleted"}
