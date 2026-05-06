from PySide6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox, QFrame, QComboBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from services.auth_service import AuthService

class RegisterWindow(QWidget):
    def __init__(self, callback):
        super().__init__()
        self.callback = callback
        self.auth_service = AuthService()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Регистрация')
        self.setFixedSize(480, 950)

        self.setStyleSheet("""
            QWidget {
                background-color: #3D1A2C;
            }
        """)

        # Главный контейнер
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(50, 50, 50, 50)
        main_layout.setSpacing(20)

        # Панель
        panel = QFrame()
        panel.setStyleSheet("""
            QFrame {
                background-color: #131313;
                border-radius: 20px;
            }
        """)
        panel_layout = QVBoxLayout()
        panel_layout.setContentsMargins(40, 40, 40, 40)
        panel_layout.setSpacing(18)

        # Заголовок
        title = QLabel('📝 РЕГИСТРАЦИЯ')
        title.setFont(QFont('Arial', 20, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet('color: #FDF5E6; padding: 9px;')
        panel_layout.addWidget(title)

        subtitle = QLabel('Создание нового аккаунта')
        subtitle.setFont(QFont('Arial', 12))
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet('color: #A8BFB8; padding: 5px;')
        panel_layout.addWidget(subtitle)

        panel_layout.addSpacing(15)

        # Имя
        name_label = QLabel('👤 Имя')
        name_label.setStyleSheet('color: #FDF5E6; font-weight: bold; font-size: 13px;')
        panel_layout.addWidget(name_label)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText('Введите ваше имя')
        self.name_input.setFont(QFont('Arial', 13))
        self.name_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                background-color: #131313;
                color: #FDF5E6;
                selection-background-color: #A8BFB8;
                selection-color: #131313;
            }
            QLineEdit:focus {
                border: 2px solid #FDF5E6;
            }
            QLineEdit::placeholder {
                color: #A8BFB8;
            }
        """)
        panel_layout.addWidget(self.name_input)

        # Email
        email_label = QLabel('📧 Email')
        email_label.setStyleSheet('color: #FDF5E6; font-weight: bold; font-size: 13px;')
        panel_layout.addWidget(email_label)

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText('Введите ваш email')
        self.email_input.setFont(QFont('Arial', 13))
        self.email_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                background-color: #131313;
                color: #FDF5E6;
                selection-background-color: #A8BFB8;
                selection-color: #131313;
            }
            QLineEdit:focus {
                border: 2px solid #FDF5E6;
            }
            QLineEdit::placeholder {
                color: #A8BFB8;
            }
        """)
        panel_layout.addWidget(self.email_input)

        # Логин
        login_label = QLabel('🔑 Логин')
        login_label.setStyleSheet('color: #FDF5E6; font-weight: bold; font-size: 13px;')
        panel_layout.addWidget(login_label)

        self.login_input = QLineEdit()
        self.login_input.setPlaceholderText('Придумайте логин')
        self.login_input.setFont(QFont('Arial', 13))
        self.login_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                background-color: #131313;
                color: #FDF5E6;
                selection-background-color: #A8BFB8;
                selection-color: #131313;
            }
            QLineEdit:focus {
                border: 2px solid #FDF5E6;
            }
            QLineEdit::placeholder {
                color: #A8BFB8;
            }
        """)
        panel_layout.addWidget(self.login_input)

        # Пароль
        password_label = QLabel('🔒 Пароль')
        password_label.setStyleSheet('color: #FDF5E6; font-weight: bold; font-size: 13px;')
        panel_layout.addWidget(password_label)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText('Придумайте пароль')
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setFont(QFont('Arial', 13))
        self.password_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                background-color: #131313;
                color: #FDF5E6;
                selection-background-color: #A8BFB8;
                selection-color: #131313;
            }
            QLineEdit:focus {
                border: 2px solid #FDF5E6;
            }
            QLineEdit::placeholder {
                color: #A8BFB8;
            }
        """)
        panel_layout.addWidget(self.password_input)

        # Подтверждение пароля
        confirm_label = QLabel('🔒 Подтвердите пароль')
        confirm_label.setStyleSheet('color: #FDF5E6; font-weight: bold; font-size: 13px;')
        panel_layout.addWidget(confirm_label)

        self.confirm_input = QLineEdit()
        self.confirm_input.setPlaceholderText('Повторите пароль')
        self.confirm_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.confirm_input.setFont(QFont('Arial', 13))
        self.confirm_input.setStyleSheet("""
            QLineEdit {
                padding: 10px;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                background-color: #131313;
                color: #FDF5E6;
                selection-background-color: #A8BFB8;
                selection-color: #131313;
            }
            QLineEdit:focus {
                border: 2px solid #FDF5E6;
            }
            QLineEdit::placeholder {
                color: #A8BFB8;
            }
        """)
        panel_layout.addWidget(self.confirm_input)

        panel_layout.addSpacing(15)

        # Кнопка регистрации
        self.register_button = QPushButton('ЗАРЕГИСТРИРОВАТЬСЯ')
        self.register_button.setFont(QFont('Arial', 14, QFont.Bold))
        self.register_button.setCursor(Qt.PointingHandCursor)
        self.register_button.setMinimumHeight(55)
        self.register_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #6B3B4A, stop:1 #8B4B5A);
                color: #FDF5E6;
                padding: 10px;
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
        self.register_button.clicked.connect(self.register)
        panel_layout.addWidget(self.register_button)

        # Кнопка назад
        self.back_button = QPushButton('← Назад ко входу')
        self.back_button.setFont(QFont('Arial', 12))
        self.back_button.setCursor(Qt.PointingHandCursor)
        self.back_button.setMinimumHeight(45)
        self.back_button.setStyleSheet("""
            QPushButton {
                background-color: #2D2D2D;
                color: #A8BFB8;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #6B3B4A;
                color: #FDF5E6;
            }
        """)
        self.back_button.clicked.connect(self.go_back)
        panel_layout.addWidget(self.back_button)

        panel.setLayout(panel_layout)
        main_layout.addWidget(panel)

        self.setLayout(main_layout)

    def register(self):
        name = self.name_input.text().strip()
        email = self.email_input.text().strip()
        login = self.login_input.text().strip()
        password = self.password_input.text()
        confirm_password = self.confirm_input.text()
        role = 'guest'

        # Валидация
        if not name or not email or not login or not password:
            QMessageBox.warning(self, 'Ошибка', 'Заполните все поля')
            return

        if len(login) < 4:
            QMessageBox.warning(self, 'Ошибка', 'Логин должен быть не менее 4 символов')
            return

        if len(password) < 6:
            QMessageBox.warning(self, 'Ошибка', 'Пароль должен быть не менее 6 символов')
            return

        if password != confirm_password:
            QMessageBox.warning(self, 'Ошибка', 'Пароли не совпадают')
            return

        # Регистрация
        result = self.auth_service.register(name, email, login, password, role)

        if result['success']:
            QMessageBox.information(self, '✅ Успех', f"Регистрация успешна!\n\nЛогин: {login}\n\nТеперь войдите в систему.")
            self.callback()  # Возврат к окну входа
            self.close()
        else:
            QMessageBox.critical(self, '❌ Ошибка', result['error'])

    def go_back(self):
        self.callback()
        self.close()
