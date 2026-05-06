from datetime import datetime
from database.connection import DatabaseManager
from database.models import Booking, Room, User
from patterns.state import BookingContext
from patterns.template import UserManager

class BookingService:

    def __init__(self):
        self.db = DatabaseManager()

    def is_room_available_for_dates(self, room_id, check_in, check_out):
        session = self.db.session
        try:
            # Ищем пересечения с существующими бронированиями
            overlapping_booking = session.query(Booking).filter(
                Booking.room_id == room_id,
                Booking.status.in_(['reserved', 'checked_in']),
                # Проверка на пересечение дат
                ((Booking.check_in <= check_in) & (Booking.check_out > check_in)) |
                ((Booking.check_in < check_out) & (Booking.check_out >= check_out)) |
                ((Booking.check_in >= check_in) & (Booking.check_out <= check_out))
            ).first()

            # Если есть пересечение — номер занят
            return overlapping_booking is None
        except Exception as e:
            print(f"❌ Ошибка проверки доступности: {e}")
            return False
        finally:
            session.close()

    def get_room_status_for_dates(self, room_id, check_in, check_out):
        if self.is_room_available_for_dates(room_id, check_in, check_out):
            return 'available'
        else:
            return 'occupied'

    def create_booking(self, guest_id, room_id, check_in, check_out):
        session = self.db.session
        try:
            if not self.is_room_available_for_dates(room_id, check_in, check_out):
                return {'success': False, 'error': 'Номер уже забронирован на выбранные даты'}

            room = session.query(Room).filter(Room.id == room_id).first()
            if not room:
                return {'success': False, 'error': 'Номер не найден'}

            if check_out <= check_in:
                return {'success': False, 'error': 'Дата выезда должна быть позже даты заезда'}

            days = (check_out - check_in).days

            user = session.query(User).filter(User.id == guest_id).first()
            if user:
                template = UserManager.get_template(user)
                total_price = template.calculate_price(room.price, days)
            else:
                total_price = room.price * days

            # Обновляем статус номера
            room.status = 'reserved'
            session.merge(room)

            booking = Booking(
                guest_id=guest_id,
                room_id=room_id,
                check_in=check_in,
                check_out=check_out,
                total_price=total_price,
                status='reserved'
            )

            session.add(booking)
            session.commit()

            return {'success': True, 'booking_id': booking.id, 'price': total_price}
        except Exception as e:
            session.rollback()
            print(f"❌ Ошибка создания бронирования: {e}")
            return {'success': False, 'error': str(e)}
        finally:
            session.close()

    def get_all_bookings(self):
        session = self.db.session
        try:
            return session.query(Booking).all()
        finally:
            session.close()

    def get_all_rooms(self):
        session = self.db.session
        try:
            return session.query(Room).all()
        finally:
            session.close()

    def get_room_by_id(self, room_id):
        session = self.db.session
        try:
            return session.query(Room).filter(Room.id == room_id).first()
        finally:
            session.close()

    def change_status(self, booking_id, action):
        session = self.db.session
        try:
            booking = session.query(Booking).filter(Booking.id == booking_id).first()
            if not booking:
                return {'success': False, 'error': 'Бронирование не найдено'}

            room = session.query(Room).filter(Room.id == booking.room_id).first()
            if not room:
                return {'success': False, 'error': 'Номер не найден'}

            current_status = booking.status
            if hasattr(current_status, 'value'):
                current_status = current_status.value

            context = BookingContext(booking)

            if action == 'check_in':
                success = context.check_in()
            elif action == 'check_out':
                success = context.check_out()
            elif action == 'cancel':
                success = context.cancel()
            else:
                return {'success': False, 'error': 'Неизвестное действие'}

            if success:
                new_booking_status = booking.status
                if hasattr(new_booking_status, 'value'):
                    new_booking_status = new_booking_status.value

                if new_booking_status == 'reserved':
                    room.status = 'reserved'
                elif new_booking_status == 'checked_in':
                    room.status = 'occupied'
                elif new_booking_status in ['checked_out', 'cancelled']:
                    room.status = 'available'

                session.merge(room)
                session.merge(booking)
                session.commit()
                return {'success': True}
            return {'success': False, 'error': 'Невозможно выполнить действие'}
        except Exception as e:
            session.rollback()
            print(f"❌ Ошибка изменения статуса: {e}")
            return {'success': False, 'error': str(e)}
        finally:
            session.close()

    def get_available_rooms_for_dates(self, check_in, check_out):
        session = self.db.session
        try:
            all_rooms = session.query(Room).all()
            available_rooms = []

            for room in all_rooms:
                if self.is_room_available_for_dates(room.id, check_in, check_out):
                    available_rooms.append(room)

            return available_rooms
        except Exception as e:
            print(f"❌ Ошибка получения доступных номеров: {e}")
            return []
        finally:
            session.close()

    def add_room(self, room_number, room_type, floor, price, amenities=''):
        session = self.db.session
        try:
            from database.models import Room

            # Проверка: существует ли номер с таким номером
            existing_room = session.query(Room).filter(
                Room.room_number == room_number
            ).first()

            if existing_room:
                return {'success': False, 'error': f'Номер {room_number} уже существует!'}

            # Создание нового номера
            new_room = Room(
                room_number=room_number,
                type=room_type,
                floor=floor,
                price=price,
                amenities=amenities,
                status='available'
            )

            session.add(new_room)
            session.commit()

            return {'success': True, 'room_id': new_room.id}

        except Exception as e:
            session.rollback()
            print(f"❌ Ошибка добавления номера: {e}")
            return {'success': False, 'error': str(e)}
        finally:
            session.close()

    def update_room(self, room_number, room_type, floor, price, amenities='', status='available'):
        session = self.db.session
        try:
            from database.models import Room

            # Поиск номера
            room = session.query(Room).filter(Room.room_number == room_number).first()

            if not room:
                return {'success': False, 'error': f'Номер {room_number} не найден!'}

            # Обновление данных
            room.type = room_type
            room.floor = floor
            room.price = price
            room.amenities = amenities
            room.status = status

            session.commit()

            print(f"✅ Номер обновлён: {room_number}")

            return {'success': True, 'room_id': room.id}

        except Exception as e:
            session.rollback()
            print(f"❌ Ошибка обновления номера: {e}")
            return {'success': False, 'error': str(e)}
        finally:
            session.close()
