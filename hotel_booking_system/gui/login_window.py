from PySide6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox, QFrame
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from services.auth_service import AuthService

class LoginWindow(QWidget):
    def __init__(self, callback):
        super().__init__()
        self.callback = callback
        self.auth_service = AuthService()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Система управления отелем')
        # 🔴 УВЕЛИЧЕН РАЗМЕР ОКНА
        self.setFixedSize(450, 700)

        # 🎨 ПАЛИТРА CHEVALIER
        self.setStyleSheet("""
            QWidget {
                background-color: #3D1A2C;
            }
        """)

        # Главный контейнер
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(50, 50, 50, 50)
        main_layout.setSpacing(25)

        panel = QFrame()
        panel.setStyleSheet("""
            QFrame {
                background-color: #131313;
                border-radius: 20px;
                border: 2px solid #131313;
            }
        """)
        panel_layout = QVBoxLayout()
        panel_layout.setContentsMargins(50, 50, 50, 50)
        panel_layout.setSpacing(20)

        # Заголовок
        title = QLabel('HOTEL')
        title.setFont(QFont('Arial', 22, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet('color: #FDF5E6;')
        panel_layout.addWidget(title)

        subtitle = QLabel('Вход в систему')
        subtitle.setFont(QFont('Arial', 12))
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet('color: #A8BFB8;')
        panel_layout.addWidget(subtitle)

        panel_layout.addSpacing(20)

        # Поле логина
        login_label = QLabel('👤 Логин')
        login_label.setStyleSheet('color: #FDF5E6; font-weight: bold; font-size: 13px;')
        panel_layout.addWidget(login_label)

        self.login_input = QLineEdit()
        self.login_input.setPlaceholderText('Введите ваш логин')
        self.login_input.setFont(QFont('Arial', 13))
        self.login_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                background-color: #3D1A2C;
                color: #FDF5E6;
                selection-background-color: #A8BFB8;
                selection-color: #3D1A2C;
            }
            QLineEdit:focus {
                border: 2px solid #FDF5E6;
            }
            QLineEdit::placeholder {
                color: #A8BFB8;
            }
        """)
        panel_layout.addWidget(self.login_input)

        # Поле пароля
        password_label = QLabel('🔒 Пароль')
        password_label.setStyleSheet('color: #FDF5E6; font-weight: bold; font-size: 13px;')
        panel_layout.addWidget(password_label)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText('Введите ваш пароль')
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setFont(QFont('Arial', 13))
        self.password_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                background-color: #3D1A2C;
                color: #FDF5E6;
                selection-background-color: #A8BFB8;
                selection-color: #3D1A2C;
            }
            QLineEdit:focus {
                border: 2px solid #FDF5E6;
            }
            QLineEdit::placeholder {
                color: #A8BFB8;
            }
        """)
        panel_layout.addWidget(self.password_input)

        panel_layout.addSpacing(15)

        # Кнопка входа
        self.login_button = QPushButton('ВОЙТИ В СИСТЕМУ')
        self.login_button.setFont(QFont('Arial', 14, QFont.Bold))
        self.login_button.setCursor(Qt.PointingHandCursor)
        self.login_button.setMinimumHeight(55)
        self.login_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #6B3B4A, stop:1 #8B4B5A);
                color: #FDF5E6;
                padding: 16px;
                border: none;
                border-radius: 12px;
                font-weight: bold;
                letter-spacing: 1px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #8B4B5A, stop:1 #6B3B4A);
            }
            QPushButton:pressed {
                background: #6B3B4A;
            }
        """)
        self.login_button.clicked.connect(self.login)
        panel_layout.addWidget(self.login_button)

        self.register_button = QPushButton('Нет аккаунта? Зарегистрироваться')
        self.register_button.setFont(QFont('Arial', 10))
        self.register_button.setCursor(Qt.PointingHandCursor)
        self.register_button.setMinimumHeight(45)
        self.register_button.setStyleSheet("""
            QPushButton {
                background-color: #2D2D2D;
                color: #A8BFB8;
                border-radius: 10px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #6B3B4A;
                color: #FDF5E6;
            }
        """)
        self.register_button.clicked.connect(self.open_register)
        panel_layout.addWidget(self.register_button)

        panel.setLayout(panel_layout)
        main_layout.addWidget(panel)


        self.setLayout(main_layout)

        panel.setLayout(panel_layout)
        main_layout.addWidget(panel)

    def login(self):
        login = self.login_input.text()
        password = self.password_input.text()

        if not login or not password:
            QMessageBox.warning(self, 'Ошибка', 'Введите логин и пароль')
            return

        result = self.auth_service.login(login, password)

        if result['success']:
            self.callback(result['user'])
            self.close()
        else:
            QMessageBox.critical(self, 'Ошибка', result['error'])

    def open_register(self):
        from gui.register_window import RegisterWindow
        self.register_window = RegisterWindow(self.show_login)
        self.register_window.show()
        self.close()

    def show_login(self):
        self.show()
