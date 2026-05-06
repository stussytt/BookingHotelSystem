from abc import ABC, abstractmethod

class UserTemplate(ABC):

    def __init__(self, user):
        self.user = user

    @abstractmethod
    def get_max_bookings(self):
        pass

    @abstractmethod
    def get_discount(self):
        pass

    def can_book(self, current_bookings):
        return current_bookings < self.get_max_bookings()

    def calculate_price(self, base_price, days):
        discount = self.get_discount()
        return base_price * days * (1 - discount)

class GuestTemplate(UserTemplate):
    def get_max_bookings(self):
        return 3

    def get_discount(self):
        return 0.0

class AdminTemplate(UserTemplate):
    def get_max_bookings(self):
        return 100

    def get_discount(self):
        return 0.1

class UserManager:
    @staticmethod
    def get_template(user):
        if user.role == 'admin':
            return AdminTemplate(user)
        return GuestTemplate(user)
