from fastapi import APIRouter, HTTPException, status, Depends
from datetime import timedelta
from app.schemas import UserCreate, UserLogin, Token, UserResponse
from app.auth import verify_password, get_password_hash, create_access_token
from app.database import db
from app.config import config
from app.dependencies import get_current_user
from app.models import User

router = APIRouter(prefix="/api/auth", tags=["authentication"])


@router.post("/register", response_model=Token)
async def register(user_data: UserCreate):

    with db.get_connection() as connection:
        cursor = connection.cursor(dictionary=True)

        # Check if user exists
        cursor.execute(
            "SELECT id FROM users WHERE username = %s OR email = %s",
            (user_data.username, user_data.email)
        )
        existing_user = cursor.fetchone()

        if existing_user:
            cursor.close()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username or email already registered"
            )

        # Create new user
        password_hash = get_password_hash(user_data.password)

        cursor.execute(
            "INSERT INTO users (username, email, password_hash, role) VALUES (%s, %s, %s, %s)",
            (user_data.username, user_data.email, password_hash, "user")
        )

        user_id = cursor.lastrowid

        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        new_user_data = cursor.fetchone()

        cursor.close()

    # Create token
    access_token_expires = timedelta(minutes=config.ACCESS_TOKEN_EXPIRE_MINUTES)

    access_token = create_access_token(
        data={"sub": new_user_data['username'], "role": new_user_data['role']},
        expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserResponse.model_validate(new_user_data)
    }


@router.post("/login", response_model=Token)
async def login(login_data: UserLogin):

    with db.get_connection() as connection:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE username = %s AND is_active = TRUE",
            (login_data.username,)
        )

        user_data = cursor.fetchone()
        cursor.close()

    if not user_data or not verify_password(
        login_data.password,
        user_data['password_hash']
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(
        minutes=config.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    access_token = create_access_token(
        data={"sub": user_data['username'], "role": user_data['role']},
        expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserResponse.model_validate(user_data)
    }


@router.post("/logout")
async def logout(current_user: User = Depends(get_current_user)):
    return {"message": "Successfully logged out"}