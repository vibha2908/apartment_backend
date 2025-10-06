from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, database
from pydantic import BaseModel

router = APIRouter(prefix="/residents", tags=["Residents"])

# ✅ Pydantic schema
class ResidentBase(BaseModel):
    name: str
    email: str
    apartment_id: int

class ResidentCreate(ResidentBase):
    pass

class ResidentResponse(ResidentBase):
    id: int

    class Config:
        from_attributes = True  # For Pydantic v2

# ✅ Create Resident
@router.post("/", response_model=ResidentResponse)
def create_resident(resident: ResidentCreate, db: Session = Depends(database.get_db)):
    db_resident = models.Resident(**resident.dict())
    db.add(db_resident)
    db.commit()
    db.refresh(db_resident)
    return db_resident

# ✅ Get all Residents
@router.get("/", response_model=list[ResidentResponse])
def get_residents(db: Session = Depends(database.get_db)):
    return db.query(models.Resident).all()

# ✅ Get one Resident
@router.get("/{resident_id}", response_model=ResidentResponse)
def get_resident(resident_id: int, db: Session = Depends(database.get_db)):
    resident = db.query(models.Resident).filter(models.Resident.id == resident_id).first()
    if not resident:
        raise HTTPException(status_code=404, detail="Resident not found")
    return resident

# ✅ Update Resident
@router.put("/{resident_id}", response_model=ResidentResponse)
def update_resident(resident_id: int, updated: ResidentCreate, db: Session = Depends(database.get_db)):
    resident = db.query(models.Resident).filter(models.Resident.id == resident_id).first()
    if not resident:
        raise HTTPException(status_code=404, detail="Resident not found")
    for key, value in updated.dict().items():
        setattr(resident, key, value)
    db.commit()
    db.refresh(resident)
    return resident

# ✅ Delete Resident
@router.delete("/{resident_id}")
def delete_resident(resident_id: int, db: Session = Depends(database.get_db)):
    resident = db.query(models.Resident).filter(models.Resident.id == resident_id).first()
    if not resident:
        raise HTTPException(status_code=404, detail="Resident not found")
    db.delete(resident)
    db.commit()
    return {"message": "Resident deleted successfully"}
