# SQLAlchemy imports
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


# Smart device database model
class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    device_type = Column(String(50), nullable=False)
    manufacturer = Column(String(100), nullable=True)
    model = Column(String(100), nullable=True)

    room_id = Column(Integer, ForeignKey("rooms.id"), nullable=False)

    is_online = Column(Boolean, default=False)
    is_enabled = Column(Boolean, default=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    room = relationship("Room", back_populates="devices")
    device_state = relationship(
    "DeviceState",
    back_populates="device",
    uselist=False
)