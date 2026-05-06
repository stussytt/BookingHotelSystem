import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PySide6.QtWidgets import QApplication
from gui.login_window import LoginWindow
from gui.main_window import MainWindow
from database.connection import DatabaseManager

class Application:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.db = DatabaseManager()
        self.current_user = None
        self.main_window = None

    def show_login(self):
        self.login_window = LoginWindow(self.on_login_success)
        self.login_window.show()

    def on_login_success(self, user):
        self.current_user = user
        self.main_window = MainWindow(user)
        self.main_window.logout_signal.connect(self.show_login)
        self.main_window.show()

    def run(self):
        self.show_login()
        sys.exit(self.app.exec())

if __name__ == '__main__':
    app = Application()
    app.run()
