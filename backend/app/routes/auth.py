
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.models.role import Role
from app.core.security import verify_password, create_access_token
from app.core.dependencies import get_current_user
from app.schemas.user import UserResponse


# Create authentication router
router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)



# LOGIN API


@router.post("/login")
def login(
    # Receive username and password
    form_data: OAuth2PasswordRequestForm = Depends(),

    # Get database session
    db: Session = Depends(get_db)
):

    # Find user by email
    user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    # Verify user and password
    if not user or not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # Find user's role
    role = db.query(Role).filter(
        Role.id == user.role_id
    ).first()

    # Generate JWT access token
    access_token = create_access_token({
        "sub": str(user.id),
        "role": role.name if role else None
    })

    # Return access token
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }



# GET MY PROFILE API


@router.get("/me", response_model=UserResponse)
def get_my_profile(
    # Get authenticated user
    current_user: User = Depends(get_current_user)
):
    # Return current user's profile
    return current_user
