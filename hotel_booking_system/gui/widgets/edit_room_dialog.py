from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel,
                                QLineEdit, QSpinBox, QComboBox, QPushButton,
                                QMessageBox, QFrame, QFormLayout)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class EditRoomDialog(QDialog):

    def __init__(self, room_data, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f'✏️ Редактирование номера {room_data["room_number"]}')
        self.setFixedSize(500, 550)
        self.room_data = room_data
        self.init_ui()

    def init_ui(self):
        self.setStyleSheet("""
            QDialog {
                background-color: #3D1A2C;
            }
        """)

        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # Заголовок
        title = QLabel(f'✏️ РЕДАКТИРОВАНИЕ НОМЕРА {self.room_data["room_number"]}')
        title.setFont(QFont('Arial', 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet('color: #FDF5E6; padding: 10px;')
        layout.addWidget(title)

        # Панель формы
        form_panel = QFrame()
        form_panel.setStyleSheet("""
            QFrame {
                background-color: #131313;
                border-radius: 15px;
                border: 2px solid #6B3B4A;
            }
        """)
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        form_layout.setContentsMargins(25, 25, 25, 25)

        # Номер комнаты
        self.room_number_input = QLineEdit()
        self.room_number_input.setText(self.room_data['room_number'])
        self.room_number_input.setReadOnly(True)
        self.room_number_input.setFont(QFont('Arial', 12))
        self.room_number_input.setStyleSheet("""
            QLineEdit {
                padding: 12px;
                border: 2px solid #404040;
                border-radius: 8px;
                background-color: #2D2D2D;
                color: #A8BFB8;
                font-size: 12px;
                min-height: 45px;
            }
        """)
        form_layout.addRow(QLabel('🚪 Номер комнаты:'), self.room_number_input)

        # Тип номера
        self.room_type_combo = QComboBox()
        self.room_type_combo.addItems(['Standard', 'Comfort', 'Deluxe', 'Suite', 'Presidential'])
        self.room_type_combo.setCurrentText(self.room_data['type'])
        self.room_type_combo.setMinimumHeight(45)
        self.room_type_combo.setStyleSheet(self._input_style())
        form_layout.addRow(QLabel('📋 Тип номера:'), self.room_type_combo)

        # Этаж
        self.floor_spin = QSpinBox()
        self.floor_spin.setRange(1, 20)
        self.floor_spin.setValue(self.room_data['floor'])
        self.floor_spin.setMinimumHeight(45)
        self.floor_spin.setStyleSheet(self._input_style())
        form_layout.addRow(QLabel('🏗️ Этаж:'), self.floor_spin)

        # Цена
        self.price_spin = QSpinBox()
        self.price_spin.setRange(1000, 100000)
        self.price_spin.setValue(self.room_data['price'])
        self.price_spin.setSuffix(' руб.')
        self.price_spin.setMinimumHeight(45)
        self.price_spin.setStyleSheet(self._input_style())
        form_layout.addRow(QLabel('💰 Цена за ночь:'), self.price_spin)

        # Удобства
        self.amenities_input = QLineEdit()
        self.amenities_input.setText(self.room_data.get('amenities', ''))
        self.amenities_input.setPlaceholderText('TV, WiFi, Кондиционер, Мини-бар...')
        self.amenities_input.setFont(QFont('Arial', 12))
        self.amenities_input.setStyleSheet(self._input_style())
        form_layout.addRow(QLabel('✨ Удобства:'), self.amenities_input)

        # Статус
        self.status_combo = QComboBox()
        self.status_combo.addItems(['available', 'reserved', 'occupied', 'maintenance'])
        current_status = self.room_data.get('status', 'available')
        if hasattr(current_status, 'value'):
            current_status = current_status.value
        elif hasattr(current_status, 'name'):
            current_status = current_status.name.lower()
        self.status_combo.setCurrentText(current_status)
        self.status_combo.setMinimumHeight(45)
        self.status_combo.setStyleSheet(self._input_style())
        form_layout.addRow(QLabel('📊 Статус:'), self.status_combo)

        form_panel.setLayout(form_layout)
        layout.addWidget(form_panel)

        # Кнопки
        btn_layout = QHBoxLayout()

        self.save_btn = QPushButton('💾 Сохранить изменения')
        self.save_btn.setFont(QFont('Arial', 13, QFont.Bold))
        self.save_btn.setMinimumHeight(50)
        self.save_btn.setCursor(Qt.PointingHandCursor)
        self.save_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #27ae60, stop:1 #2ecc71);
                color: white;
                border: none;
                border-radius: 10px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #2ecc71, stop:1 #27ae60);
            }
            QPushButton:pressed {
                background: #27ae60;
            }
        """)
        self.save_btn.clicked.connect(self.save_room)
        btn_layout.addWidget(self.save_btn)

        self.cancel_btn = QPushButton('❌ Отмена')
        self.cancel_btn.setFont(QFont('Arial', 13, QFont.Bold))
        self.cancel_btn.setMinimumHeight(50)
        self.cancel_btn.setCursor(Qt.PointingHandCursor)
        self.cancel_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #e74c3c, stop:1 #c0392b);
                color: white;
                border: none;
                border-radius: 10px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #c0392b, stop:1 #e74c3c);
            }
            QPushButton:pressed {
                background: #e74c3c;
            }
        """)
        self.cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(self.cancel_btn)

        layout.addLayout(btn_layout)
        self.setLayout(layout)

    def _input_style(self):
        return """
            QLineEdit, QSpinBox, QComboBox {
                padding: 12px;
                border: 2px solid #6B3B4A;
                border-radius: 8px;
                background-color: #131313;
                color: #FDF5E6;
                font-size: 12px;
                min-height: 45px;
            }
            QLineEdit:focus, QSpinBox:focus, QComboBox:focus {
                border: 2px solid #FDF5E6;
            }
            QLabel {
                color: #FDF5E6;
                font-weight: bold;
                font-size: 12px;
            }
        """

    def save_room(self):
        room_type = self.room_type_combo.currentText()
        floor = self.floor_spin.value()
        price = self.price_spin.value()
        amenities = self.amenities_input.text().strip()
        status = self.status_combo.currentText()

        if not amenities:
            amenities = 'Базовые удобства'

        # Подготовка данных
        updated_data = {
            'room_number': self.room_data['room_number'],
            'type': room_type,
            'floor': floor,
            'price': price,
            'amenities': amenities,
            'status': status
        }

        self.updated_data = updated_data
        self.accept()
