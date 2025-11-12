from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from ..models import Role, Permission, Resource, AccessRule, User, user_roles


def has_permission(
        db: Session,
        user_id: int,
        resource_name: str,
        permission_name: str
) -> bool:
    """
    Проверяет, имеет ли пользователь право на действие с ресурсом.

    :param db: сессия БД
    :param user_id: ID пользователя
    :param resource_name: название ресурса (например, 'users')
    :param permission_name: название права (например, 'read')
    :return: True, если доступ разрешён
    """

    # 1. Получаем ID ресурса
    resource = db.query(Resource).filter(Resource.name == resource_name).first()
    if not resource:
        return False  # Ресурс не найден

    # 2. Получаем ID права
    permission = db.query(Permission).filter(Permission.name == permission_name).first()
    if not permission:
        return False  # Право не найдено

    # 3. Получаем роли пользователя
    user_roles = db.query(user_roles.c.role_id).filter(
        user_roles.c.user_id == user_id
    ).all()
    role_ids = [r.role_id for r in user_roles]

    if not role_ids:
        return False  # У пользователя нет ролей

    # 4. Проверяем, есть ли правило доступа для хотя бы одной роли
    rule = db.query(AccessRule).filter(
        AccessRule.role_id.in_(role_ids),
        AccessRule.resource_id == resource.id,
        AccessRule.permission_id == permission.id
    ).first()

    return rule is not None


def check_access(
        db: Session,
        user_id: int,
        resource_name: str,
        permission_name: str
):
    """
    Вызывает исключение, если доступ запрещён.
    Используется как декоратор/middleware.
    """
    if not has_permission(db, user_id, resource_name, permission_name):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Доступ к ресурсу '{resource_name}' с правом '{permission_name}' запрещён"
        )