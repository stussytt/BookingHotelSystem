from abc import ABC, abstractmethod

class BookingState(ABC):

    @abstractmethod
    def check_in(self, booking):
        """Заселение гостя"""
        pass

    @abstractmethod
    def check_out(self, booking):
        """Выселение гостя"""
        pass

    @abstractmethod
    def cancel(self, booking):
        """Отмена бронирования"""
        pass


class ReservedState(BookingState):
    """Состояние: Забронировано"""

    def check_in(self, booking):
        booking.status = 'checked_in'
        return True

    def check_out(self, booking):
        # Нельзя выселить, если не заселён
        return False

    def cancel(self, booking):
        booking.status = 'cancelled'
        return True


class CheckedInState(BookingState):
    """Состояние: Заселено"""

    def check_in(self, booking):
        # Нельзя заселить повторно
        return False

    def check_out(self, booking):
        booking.status = 'checked_out'
        return True

    def cancel(self, booking):
        booking.status = 'cancelled'
        return True


class CheckedOutState(BookingState):
    """Состояние: Выселено"""

    def check_in(self, booking):
        return False

    def check_out(self, booking):
        return False

    def cancel(self, booking):
        return False


class CancelledState(BookingState):
    """Состояние: Отменено"""

    def check_in(self, booking):
        return False

    def check_out(self, booking):
        return False

    def cancel(self, booking):
        return False


class BookingContext:
    """Контекст бронирования"""

    def __init__(self, booking):
        self.booking = booking
        self._state = self._get_state()

    def _get_state(self):
        """Получение текущего состояния"""
        status = self.booking.status
        if hasattr(status, 'value'):
            status = status.value
        elif hasattr(status, 'name'):
            status = status.name.lower()

        if status == 'reserved':
            return ReservedState()
        elif status == 'checked_in':
            return CheckedInState()
        elif status == 'checked_out':
            return CheckedOutState()
        elif status == 'cancelled':
            return CancelledState()
        else:
            return ReservedState()

    def check_in(self):
        """Выполнить заселение"""
        if self._state.check_in(self.booking):
            self._state = CheckedInState()
            return True
        return False

    def check_out(self):
        """Выполнить выселение"""
        if self._state.check_out(self.booking):
            self._state = CheckedOutState()
            return True
        return False

    def cancel(self):
        """Выполнить отмену"""
        if self._state.cancel(self.booking):
            self._state = CancelledState()
            return True
        return False
