from enum import Enum

class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"

class User:
    def __init__(self, id, username, email, password_hash, role, is_active=True):
        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.role = role
        self.is_active = is_active
    
    @staticmethod
    def from_dict(data):
        return User(
            id=data.get('id'),
            username=data.get('username'),
            email=data.get('email'),
            password_hash=data.get('password_hash'),
            role=data.get('role'),
            is_active=data.get('is_active', True)
        )