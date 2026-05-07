from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import SessionLocal
from crud import item as crud_item
from utils import get_current_user

router = APIRouter()


# ----------------------
# DB Dependency
# ----------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ----------------------
# CREATE Item
# ----------------------
@router.post("/", response_model=schemas.ItemResponse)
def create_item(
    item: schemas.ItemCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return crud_item.create_item(db, item, current_user.id)


# ----------------------
# GET All Items (FILTERED BY USER)
# ----------------------
@router.get("/", response_model=list[schemas.ItemResponse])
def get_items(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return db.query(models.Item).filter(
        models.Item.owner_id == current_user.id
    ).all()


# ----------------------
# GET Single Item
# ----------------------
@router.get("/{item_id}", response_model=schemas.ItemResponse)
def get_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    item = db.query(models.Item).filter(
        models.Item.id == item_id,
        models.Item.owner_id == current_user.id
    ).first()

    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    return item


# ----------------------
# UPDATE Item
# ----------------------
@router.put("/{item_id}", response_model=schemas.ItemResponse)
def update_item(
    item_id: int,
    item: schemas.ItemCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    db_item = db.query(models.Item).filter(
        models.Item.id == item_id,
        models.Item.owner_id == current_user.id
    ).first()

    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")

    db_item.name = item.name
    db_item.description = item.description
    db.commit()
    db.refresh(db_item)

    return db_item


# ----------------------
# DELETE Item
# ----------------------
@router.delete("/{item_id}")
def delete_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    db_item = db.query(models.Item).filter(
        models.Item.id == item_id,
        models.Item.owner_id == current_user.id
    ).first()

    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")

    db.delete(db_item)
    db.commit()

    return {"message": "Deleted successfully"}