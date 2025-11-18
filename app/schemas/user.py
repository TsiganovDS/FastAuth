from datetime import datetime

from pydantic import BaseModel, field_serializer, ConfigDict
from typing import Optional

class UserBase(BaseModel):
    username: str
    first_name: str
    last_name: str
    patronymic: Optional[str] = None
    email: str

class UserCreate(UserBase):
    password: str

class UserUpdate(UserBase):
    # Поля, которые можно обновлять
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    patronymic: Optional[str] = None
    email: Optional[str] = None
    is_active: Optional[bool] = None

    model_config = ConfigDict(
        ser_json_timedelta='iso8601',
        ser_json_bytes='utf8',
        validate_assignment=True
    )

class UserOut(UserBase):
    id: int
    first_name: str
    last_name: str
    patronymic: str | None = None
    email: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

    @field_serializer('created_at', 'updated_at')
    def serialize_datetime(self, value: datetime) -> str:
        return value.isoformat()

    model_config = ConfigDict(
        ser_json_timedelta='iso8601',
        ser_json_bytes='utf8',
        json_encoders={
                          datetime: lambda v: v.isoformat()
                      }
    )

