from fastapi import APIRouter, HTTPException, status

from app.models.user import User
from app.schemas.user import LoginRequest, LoginResponse, UserCreate, UserResponse
from app.storage import users_by_email, users_by_id


router = APIRouter()


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(payload: UserCreate) -> User:
    email = payload.email.lower()
    if email in users_by_email:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A user with this email already exists.",
        )

    user = User(
        name=payload.name,
        email=email,
        password=payload.password,
        role=payload.role,
    )
    users_by_id[user.id] = user
    users_by_email[email] = user
    return user


@router.post("/login", response_model=LoginResponse)
def login(payload: LoginRequest) -> LoginResponse:
    user = users_by_email.get(payload.email.lower())
    if not user or user.password != payload.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    return LoginResponse(
        access_token=f"dev-token-{user.id}",
        token_type="bearer",
        user=UserResponse.model_validate(user),
    )


@router.get("", response_model=list[UserResponse])
def get_users() -> list[User]:
    return list(users_by_id.values())
