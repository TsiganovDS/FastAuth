import os
import subprocess
import sys
from pathlib import Path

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

def createsuperuser():
    """Создать суперпользователя (пример кастомной команды)."""
    # Тут логика создания админа через ваш сервис
    print("Создайте суперпользователя вручную или допишите логику.")

def runserver():
    """Запустить сервер (аналог runserver)."""
    print("Запускаем сервер...")
    run_command(["uvicorn", "app.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"])

def shell():
    """Открыть Python-шелл с доступом к моделям."""
    import code
    from app.database import SessionLocal
    from app.models import *  # импортируйте нужные модели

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
        createsuperuser()

    else:
        print(f"Неизвестная команда: {command}")
        print("Доступные: makemigrations, migrate, runserver, shell, createsuperuser")