from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, CheckConstraint
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime
import enum

Base = declarative_base()

class UserRole(enum.Enum):
    GUEST = "guest"
    ADMIN = "admin"

class BookingStatus(enum.Enum):
    RESERVED = "reserved"
    CHECKED_IN = "checked_in"
    CHECKED_OUT = "checked_out"
    CANCELLED = "cancelled"

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)
    role = Column(Enum(UserRole, native_enum=False, values_callable=lambda obj: [e.value for e in obj]), default=UserRole.GUEST)
    login = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(256), nullable=False)
    phone = Column(String(20))
    created_at = Column(DateTime, default=datetime.utcnow)

    bookings = relationship('Booking', back_populates='guest')

class Room(Base):
    __tablename__ = 'rooms'

    id = Column(Integer, primary_key=True)
    room_number = Column(String(10), unique=True, nullable=False)
    type = Column(String(50), nullable=False)
    price = Column(Float, nullable=False)
    capacity = Column(Integer, default=2)
    floor = Column(Integer, default=1)
    status = Column(String(20), default='available')
    amenities = Column(String(200))
    created_at = Column(DateTime, default=datetime.utcnow)

    bookings = relationship('Booking', back_populates='room')

class Booking(Base):
    __tablename__ = 'bookings'

    id = Column(Integer, primary_key=True)
    guest_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    room_id = Column(Integer, ForeignKey('rooms.id'), nullable=False)
    check_in = Column(DateTime, nullable=False)
    check_out = Column(DateTime, nullable=False)
    status = Column(Enum(BookingStatus, native_enum=False, values_callable=lambda obj: [e.value for e in obj]), default=BookingStatus.RESERVED)
    total_price = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        CheckConstraint('check_out > check_in', name='check_dates'),
    )

    guest = relationship('User', back_populates='bookings')
    room = relationship('Room', back_populates='bookings')
