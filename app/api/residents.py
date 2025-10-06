from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.resident import Resident as ResidentModel
from app.schemas.resident import Resident, ResidentCreate, ResidentUpdate

router = APIRouter(prefix="/api/residents", tags=["residents"])

@router.get("/", response_model=List[Resident])
async def get_residents(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    search: Optional[str] = Query(None),
    is_active: Optional[bool] = Query(None),
    db: Session = Depends(get_db)
):
    """Get all residents with optional filtering"""
    query = db.query(ResidentModel)
    
    if search:
        query = query.filter(
            (ResidentModel.name.contains(search)) | 
            (ResidentModel.flat_no.contains(search))
        )
    
    if is_active is not None:
        query = query.filter(ResidentModel.is_active == is_active)
    
    residents = query.offset(skip).limit(limit).all()
    return residents

@router.get("/{resident_id}", response_model=Resident)
async def get_resident(resident_id: str, db: Session = Depends(get_db)):
    """Get a specific resident by ID"""
    resident = db.query(ResidentModel).filter(ResidentModel.resident_id == resident_id).first()
    if not resident:
        raise HTTPException(status_code=404, detail="Resident not found")
    return resident

@router.post("/", response_model=Resident, status_code=201)
async def create_resident(resident: ResidentCreate, db: Session = Depends(get_db)):
    """Create a new resident"""
    existing = db.query(ResidentModel).filter(ResidentModel.flat_no == resident.flat_no).first()
    if existing:
        raise HTTPException(status_code=400, detail="Flat number already exists")
    
    db_resident = ResidentModel(**resident.dict())
    db.add(db_resident)
    db.commit()
    db.refresh(db_resident)
    return db_resident

@router.put("/{resident_id}", response_model=Resident)
async def update_resident(
    resident_id: str, 
    resident_update: ResidentUpdate, 
    db: Session = Depends(get_db)
):
    """Update an existing resident"""
    resident = db.query(ResidentModel).filter(ResidentModel.resident_id == resident_id).first()
    if not resident:
        raise HTTPException(status_code=404, detail="Resident not found")
    
    update_data = resident_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(resident, field, value)
    
    db.commit()
    db.refresh(resident)
    return resident

@router.delete("/{resident_id}")
async def delete_resident(resident_id: str, db: Session = Depends(get_db)):
    """Deactivate a resident"""
    resident = db.query(ResidentModel).filter(ResidentModel.resident_id == resident_id).first()
    if not resident:
        raise HTTPException(status_code=404, detail="Resident not found")
    
    resident.is_active = False
    db.commit()
    return {"message": "Resident deactivated successfully"}