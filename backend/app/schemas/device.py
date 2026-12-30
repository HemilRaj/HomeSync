from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class DeviceBase(BaseModel):
    name: str
    device_type: str
    manufacturer: Optional[str] = None
    model: Optional[str] = None
    room_id: int


class DeviceCreate(DeviceBase):
    pass


class DeviceUpdate(BaseModel):
    name: Optional[str] = None
    device_type: Optional[str] = None
    manufacturer: Optional[str] = None
    model: Optional[str] = None
    room_id: Optional[int] = None


class DeviceResponse(DeviceBase):
    id: int
    is_online: bool
    is_enabled: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)