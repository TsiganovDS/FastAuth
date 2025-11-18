from fastapi import FastAPI, Depends, HTTPException, status, APIRouter
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt
from sqlalchemy import func
from sqlalchemy.orm import Session

router = APIRouter()

app = FastAPI(title="Auth & ACL System")


from app.database import get_db, Base, engine
from app.models import User, Role, user_roles
from app.schemas.user import UserOut, UserCreate, UserUpdate
from app.schemas.auth import Token
from app.services.auth_service import (
    authenticate_user, login_for_access_token, hash_password, SECRET_KEY, ALGORITHM
)
from .services.acl_service import check_access


# OAuth2 для получения токена
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")



# Вспомогательные функции
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Не удалось определить пользователя"
            )
    except jwt.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный токен"
        )
    user = db.query(User).filter(User.email == email).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Пользователь не найден"
        )
    return user



# Маршруты
@app.post("/auth/register", response_model=UserOut)
def register(user: UserCreate, db: Session = Depends(get_db)):
    # Проверка на существование email
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email уже зарегистрирован"
        )

    # Создание пользователя
    hashed_password = hash_password(user.password)
    db_user = User(
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name,
        patronymic=user.patronymic,
        email=user.email,
        password_hash=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    # Назначаем роль 'user' по умолчанию
    role = db.query(Role).filter(Role.name == "user").first()
    if role:
        db.execute(user_roles.insert().values(user_id=db_user.id, role_id=role.id))
        db.commit()

    return db_user



@app.post("/auth/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return login_for_access_token(db, form_data)


@app.post("/auth/logout")
def logout(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return {"message": "Logged out successfully"}



@app.get("/users/me", response_model=UserOut)
def read_user_me(current_user: User = Depends(get_current_user)):
    return current_user



@app.put("/users/me", response_model=UserOut)
def update_user_me(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    current_user.first_name = user_update.first_name
    current_user.last_name = user_update.last_name
    current_user.patronymic = user_update.patronymic
    current_user.updated_at = func.now()
    db.commit()
    db.refresh(current_user)
    return current_user



@app.delete("/users/me")
def delete_user_me(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    current_user.is_active = False
    db.commit()
    return {"message": "Аккаунт успешно деактивирован"}



@app.get("/articles")
def get_articles(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Проверяем право 'read' на ресурс 'articles'
    check_access(db, current_user.id, "articles", "read")
    return {"message": "Список статей (пример)"}


@app.post("/articles")
def create_article(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Проверяем право 'write' на ресурс 'articles'
    check_access(db, current_user.id, "articles", "write")
    return {"message": "Статья создана (пример)"}


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9052)
