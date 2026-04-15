from fastapi import APIRouter, Depends, HTTPException, status
from app.dependencies import get_current_user, get_current_admin_user
from app.database import db
from app.schemas import UserResponse
from app.models import User

router = APIRouter(prefix="/api/users", tags=["users"])

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    return UserResponse.model_validate(current_user.__dict__)

@router.get("/", response_model=list[UserResponse])
async def get_all_users(admin_user: User = Depends(get_current_admin_user)):
    connection = db.get_connection().__enter__()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    return [UserResponse.model_validate(user) for user in users]

@router.put("/{user_id}/role")
async def update_user_role(user_id: int, role: str, admin_user: User = Depends(get_current_admin_user)):
    if role not in ['admin', 'user']:
        raise HTTPException(status_code=400, detail="Invalid role")
    
    connection = db.get_connection().__enter__()
    cursor = connection.cursor()
    cursor.execute("UPDATE users SET role = %s WHERE id = %s", (role, user_id))
    connection.commit()
    cursor.close()
    
    return {"message": "User role updated successfully"}