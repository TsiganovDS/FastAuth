import getpass
import os
import subprocess
import sys

from pathlib import Path
from typing import Optional

from sqlalchemy.orm import Session

from app.models.user import User


def run_command(command: list, cwd: Path = None):
    """Выполнить команду в терминале."""
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Ошибка: {result.stderr}")
        sys.exit(1)
    print(result.stdout)

def makemigrations(message: str = "auto migration"):
    """Сгенерировать миграцию (аналог django makemigrations)."""
    print("Генерируем миграцию...")
    run_command(["alembic", "revision", "--autogenerate", "-m", message])

def migrate():
    """Применить миграции (аналог django migrate)."""
    print("Применяем миграции...")
    run_command(["alembic", "upgrade", "head"])

def createsuperuser(session: Session, username: Optional[str] = None, email: Optional[str] = None):
    """Создать суперпользователя с интерактивным вводом или по аргументам."""
    # 1. Ввод username
    while not username:
        username = input("Username: ").strip()
        if not username:
            print("Ошибка: имя пользователя не может быть пустым.")
            continue
        if session.query(User).filter_by(username=username).first():
            print(f"Ошибка: пользователь '{username}' уже существует.")
            username = None

    # 2. Ввод email
    while not email:
        email = input("Email: ").strip()
        if not email:
            print("Ошибка: email не может быть пустым.")
            continue
        if "@" not in email:
            print("Ошибка: некорректный email.")
            email = None
            continue
        if session.query(User).filter_by(email=email).first():
            print(f"Ошибка: email '{email}' уже зарегистрирован.")
            email = None


    # 3. Ввод пароля
    while True:
        password = getpass.getpass("Password: ")
        if len(password) < 8:
            print("Ошибка: пароль должен быть не менее 8 символов.")
            continue

        password_confirm = getpass.getpass("Password (again): ")
        if password != password_confirm:
            print("Ошибка: пароли не совпадают.")
            continue
        break

    # 4. Создание пользователя
    user = User(email=email)
    user.set_password(password)


    try:
        session.add(user)
        session.commit()
        print(f"\nСуперпользователь '{username}' успешно создан!")
    except Exception as e:
        session.rollback()
        print(f"\nОшибка при сохранении: {e}")

def runserver():
    """Запустить сервер (аналог runserver)."""
    print("Запускаем сервер...")
    run_command(["uvicorn", "app.main:app", "--reload", "--host", "0.0.0.0", "--port", "9052"])

def shell():
    """Открыть Python-шелл с доступом к моделям."""
    import code
    from app.database import SessionLocal
    from app.models import User, Role, Permission, Resource, AccessRule

    session = SessionLocal()
    print("Доступны: session, User, Role, Permission, Resource, AccessRule")
    code.interact(local=dict(globals(), **locals()))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Доступные команды: makemigrations, migrate, runserver, shell, createsuperuser")
        sys.exit(1)

    command = sys.argv[1]

    if command == "makemigrations":
        message = sys.argv[2] if len(sys.argv) > 2 else "auto migration"
        makemigrations(message)

    elif command == "migrate":
        migrate()

    elif command == "runserver":
        runserver()

    elif command == "shell":
        shell()

    elif command == "createsuperuser":
        createsuperuser(db)

    else:
        print(f"Неизвестная команда: {command}")
        print("Доступные: makemigrations, migrate, runserver, shell, createsuperuser")