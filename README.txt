REST API для аутентификации и управления пользователями на FastAPI. Поддерживает регистрацию, логин, ролевую модель и JWT‑токены.

## Описание

Проект предоставляет:
- Регистрацию и авторизацию пользователей.
- JWT‑аутентификацию (access/refresh‑токены).
- Ролевую модель (user/moderator/admin).
- Защищённые эндпоинты с проверкой прав.

## Технологии

- Python 3.11
- FastAPI 0.115.0
- SQLAlchemy 2.0
- PostgreSQL 16
- Pydantic 2.7
- Uvicorn 0.29.0

## Установка


1. Клонируйте репозиторий:
   git clone https://github.com/TsiganovDS/FastAuth

Создайте виртуальное окружение:
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate    # Windows

Установите зависимости:
pip install -r requirements.txt

Миграции БД
Создать миграцию
alembic revision --autogenerate -m "add users table"

Применить:
alembic upgrade head

API‑эндпоинты
Метод	Путь	        Описание
POST	/auth/login	    Получить access/refresh‑токены
POST	/auth/refresh	Обновить access‑токен
POST	/auth/logout	Аннулировать токен
GET	    /users/me	    Профиль текущего пользователя
PUT	    /users/me	    Обновить профиль
GET	    /users/	        Список пользователей (только для admin)

Запуск
python -m app.main

Схема управления ограничениями доступа (Authorization Model)
1. Общая концепция
Система реализует RBAC (Role‑Based Access Control) с элементами ABAC (Attribute‑Based Access Control).
Доступ к ресурсам регулируется:
ролями пользователей;
атрибутами объектов;
контекстными условиями (время, IP, устройство).

2. Ролевая модель
Основные роли
Роль	     Описание
user	     Базовый пользователь. Может читать свои данные, редактировать профиль.
moderator	 Имеет доступ к модерации контента, просмотру статистики.
admin	     Полный доступ ко всем функциям системы.
Иерархия ролей
admin > moderator > user
Примечание: «>» означает «имеет все права нижестоящей роли».

3. Права (permissions)
Каждой роли назначен набор прав в формате <ресурс>.<действие>:

Ресурс	   Действия	                                    Роли, имеющие доступ
user	   read_own, update_own, change_password	    user, moderator, admin
user	   read_all, create, update_any, delete_any	    moderator, admin
role	   assign, revoke	                            admin
log	       view	                                        moderator, admin
config	   edit                                     	admin

4. Правила доступа
4.1. Проверка роли
Доступ к эндпоинту разрешается, если роль пользователя входит в список разрешённых:

python
@require_roles("admin", "moderator")
def delete_user(): ...

4.2. Проверка владения ресурсом (ownership)
Пользователь может редактировать только свои данные:
if current_user.id != target_user_id:
    raise HTTPException(403, "Forbidden")

4.3. Контекстные ограничения
Время доступа: некоторые операции разрешены только в рабочие часы (9:00–18:00).
IP‑адрес: административные действия только из доверенных сетей.
Устройство: запрет доступа с неизвестных устройств.

 Хранение данных
6.1 Таблица roles
Поле	     Тип	     Описание
id	         int	     Первичный ключ
name	     str	     Название роли (user, moderator, admin)
description	 str	     Описание роли

6.2. Таблица permissions
Поле	        Тип	     Описание
id	            int	     Первичный ключ
code	        str	     Код права (user.read_own, log.view)
description	    str	     Описание права
6.3. Связь role_permissions (многие‑ко‑многим)
Поле	        Тип	     Описание
role_id	        int	     ID роли
permission_id	int	     ID права

7. Процесс назначения прав
При регистрации пользователю присваивается роль user.
Администратор может:
Назначить роль moderator через интерфейс.
Вручную добавить/удалить права для роли.

Автоматические правила:
При создании организации первый пользователь получает роль admin.
Пользователи, приглашённые по ссылке‑приглашению, получают роль user.

8. Примеры сценариев
Сценарий 1: Пользователь редактирует свой профиль
Действие: PUT /users/123

Проверка:
Роль user разрешена для эндпоинта.
current_user.id == 123 → доступ разрешён.
Сценарий 2: Модератор удаляет пользователя
Действие: DELETE /users/456

Проверка:

Роль moderator разрешена.
current_user.id != 456 → проверка владения не требуется.
Доступ разрешён.
Сценарий 3: Пользователь пытается просмотреть логи
Действие: GET /logs
Проверка: роль user не входит в список разрешённых (moderator, admin) → 403 Forbidden.