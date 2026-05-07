from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import SessionLocal
from utils import hash_password, verify_password, create_access_token

router = APIRouter()


# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ----------------------
# Register User
# ----------------------
@router.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # Hash the password before storing
    hashed_password = hash_password(user.password)

    # Create user object
    db_user = models.User(email=user.email, password=hashed_password)

    # Save to database
    db.add(db_user)
    db.commit()

    return {"message": "User created successfully"}


# ----------------------
# Login User
# ----------------------
@router.post("/login", response_model=schemas.Token)
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    # Find user by email
    db_user = db.query(models.User).filter(models.User.email == user.email).first()

    # If user not found
    if not db_user:
        raise HTTPException(status_code=400, detail="User not found")

    # Verify password
    if not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=400, detail="Incorrect password")

    # Create JWT token
    token = create_access_token({"user_id": db_user.id})

    # Return token
    return {
        "access_token": token,
        "token_type": "bearer"
    }