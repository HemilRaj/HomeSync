# SQLAlchemy imports
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


# Room database model
class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    room_type = Column(String(50), nullable=True)

    home_id = Column(Integer, ForeignKey("homes.id"), nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    home = relationship("Home", back_populates="rooms")
    devices = relationship("Device", back_populates="room")