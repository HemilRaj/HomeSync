from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.device import Device
from app.models.room import Room
from app.schemas.device import DeviceCreate, DeviceUpdate, DeviceResponse

router = APIRouter()


# Register a new device
@router.post("/", response_model=DeviceResponse, status_code=status.HTTP_201_CREATED)
def create_device(device_data: DeviceCreate, db: Session = Depends(get_db)):

    room = db.query(Room).filter(Room.id == device_data.room_id).first()

    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    new_device = Device(**device_data.model_dump())

    db.add(new_device)
    db.commit()
    db.refresh(new_device)

    return new_device


# Get all devices, optionally filtered by room
@router.get("/", response_model=List[DeviceResponse])
def get_devices(room_id: Optional[int] = None, db: Session = Depends(get_db)):

    query = db.query(Device)

    if room_id is not None:
        query = query.filter(Device.room_id == room_id)

    return query.all()


# Get a device by ID
@router.get("/{device_id}", response_model=DeviceResponse)
def get_device(device_id: int, db: Session = Depends(get_db)):

    device = db.query(Device).filter(Device.id == device_id).first()

    if not device:
        raise HTTPException(status_code=404, detail="Device not found")

    return device


# Update device information
@router.put("/{device_id}", response_model=DeviceResponse)
def update_device(
    device_id: int,
    device_data: DeviceUpdate,
    db: Session = Depends(get_db)
):

    device = db.query(Device).filter(Device.id == device_id).first()

    if not device:
        raise HTTPException(status_code=404, detail="Device not found")

    update_data = device_data.model_dump(exclude_unset=True, exclude_none=True)

    if "room_id" in update_data:
        room = db.query(Room).filter(Room.id == update_data["room_id"]).first()

        if not room:
            raise HTTPException(status_code=404, detail="Room not found")

    for key, value in update_data.items():
        setattr(device, key, value)

    db.commit()
    db.refresh(device)

    return device


# Delete a device
@router.delete("/{device_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_device(device_id: int, db: Session = Depends(get_db)):

    device = db.query(Device).filter(Device.id == device_id).first()

    if not device:
        raise HTTPException(status_code=404, detail="Device not found")

    db.delete(device)
    db.commit()

    return None