from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame, QPushButton, QHBoxLayout, QGraphicsDropShadowEffect
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont, QColor, QPalette

class RoomCard(QWidget):

    book_clicked = Signal(int)

    def __init__(self, room_data, check_in=None, check_out=None, parent=None):
        super().__init__(parent)
        self.room_id = room_data['id']
        self.room_number = room_data['room_number']
        self.room_type = room_data['type']
        self.floor = room_data['floor']
        self.price = room_data['price']
        self.status = room_data['status']
        self.amenities = room_data.get('amenities', '')
        self.check_in = check_in
        self.check_out = check_out
        self.setCursor(Qt.PointingHandCursor)

        self.init_ui()

    def init_ui(self):
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.Window, QColor('#131313'))
        palette.setColor(QPalette.Base, QColor('#131313'))
        self.setPalette(palette)

        self.setObjectName('RoomCard')

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(0)
        shadow.setYOffset(5)
        shadow.setColor(QColor(0, 0, 0, 200))
        self.setGraphicsEffect(shadow)

        self.setStyleSheet("""
            QWidget#RoomCard {
                background-color: #131313;
                border-radius: 15px;
                border: 3px solid #6B3B4A;
            }
            QWidget#RoomCard:hover {
                background-color: #1a1a1a;
                border: 3px solid #8B4B5A;
            }
        """)

        self.setContentsMargins(15, 15, 15, 15)
        self.setMinimumHeight(220)
        self.setMaximumWidth(800)

        layout = QVBoxLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(18)

        # Заголовок
        header_layout = QHBoxLayout()

        room_num_label = QLabel(f'🏢 Номер {self.room_number}')
        room_num_label.setFont(QFont('Arial', 20, QFont.Bold))
        room_num_label.setStyleSheet('color: #FDF5E6; background: transparent;')
        header_layout.addWidget(room_num_label)

        header_layout.addStretch()

        status_label = QLabel(self.get_status_text())
        status_label.setFont(QFont('Arial', 11, QFont.Bold))
        status_label.setAlignment(Qt.AlignCenter)
        status_label.setStyleSheet(self.get_status_style())
        status_label.setFixedWidth(140)
        status_label.setFixedHeight(35)
        header_layout.addWidget(status_label)

        layout.addLayout(header_layout)

        # Разделитель
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet('background-color: #6B3B4A; min-height: 3px; border-radius: 2px;')
        layout.addWidget(line)

        # Информация
        info_layout = QVBoxLayout()
        info_layout.setSpacing(12)

        type_label = QLabel(f'📋 Тип номера: {self.room_type}')
        type_label.setStyleSheet('color: #A8BFB8; font-size: 14px; background: transparent;')
        info_layout.addWidget(type_label)

        floor_label = QLabel(f'🏗️ Этаж: {self.floor}')
        floor_label.setStyleSheet('color: #A8BFB8; font-size: 14px; background: transparent;')
        info_layout.addWidget(floor_label)

        if self.amenities:
            amenities_label = QLabel(f'✨ Удобства: {self.amenities}')
            amenities_label.setStyleSheet('color: #A8BFB8; font-size: 13px; background: transparent;')
            amenities_label.setWordWrap(True)
            info_layout.addWidget(amenities_label)

        layout.addLayout(info_layout)

        # Цена и кнопка
        bottom_layout = QHBoxLayout()

        price_label = QLabel(f'{self.price:,.0f} руб./ночь')
        price_label.setFont(QFont('Arial', 18, QFont.Bold))
        price_label.setStyleSheet('color: #A8BFB8; background: transparent;')
        bottom_layout.addWidget(price_label)

        bottom_layout.addStretch()

        if self.status == 'available':
            book_btn = QPushButton('📅 Забронировать')
            book_btn.setFont(QFont('Arial', 12, QFont.Bold))
            book_btn.setFixedHeight(45)
            book_btn.setFixedWidth(180)
            book_btn.setStyleSheet("""
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #6B3B4A, stop:1 #8B4B5A);
                    color: #FDF5E6;
                    border: none;
                    border-radius: 10px;
                    padding: 10px 20px;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #8B4B5A, stop:1 #6B3B4A);
                }
                QPushButton:pressed {
                    background: #6B3B4A;
                }
            """)
            book_btn.clicked.connect(self.on_book_clicked)
            bottom_layout.addWidget(book_btn)
        else:
            unavailable_label = QLabel('⛔ Недоступен')
            unavailable_label.setFont(QFont('Arial', 12, QFont.Bold))
            unavailable_label.setStyleSheet('color: #6B3B4A; background: transparent;')
            unavailable_label.setFixedHeight(45)
            bottom_layout.addWidget(unavailable_label)

        layout.addLayout(bottom_layout)
        self.setLayout(layout)

    def get_status_text(self):
        if self.check_in and self.check_out:
            if self.status == 'available':
                return '✅ Можно забронировать'
            else:
                return '⛔ Занят'
        else:
            status_map = {
                'available': '✅ Свободен',
                'reserved': '⏳ Забронирован',
                'occupied': '🔴 Занят',
                'maintenance': '🔧 Ремонт'
            }
            return status_map.get(self.status, self.status)

    def get_status_style(self):
        if self.status == 'available':
            return 'background-color: #A8BFB8; color: #131313; border-radius: 8px;'
        elif self.status == 'reserved':
            return 'background-color: #FDF5E6; color: #131313; border-radius: 8px;'
        elif self.status == 'occupied':
            return 'background-color: #6B3B4A; color: #FDF5E6; border-radius: 8px;'
        else:
            return 'background-color: #404040; color: #FDF5E6; border-radius: 8px;'

    def on_book_clicked(self):
        self.book_clicked.emit(self.room_id)

    def mousePressEvent(self, event):
        parent = self.parent()
        if parent and hasattr(parent, 'cards_layout'):
            for i in range(parent.cards_layout.count()):
                item = parent.cards_layout.itemAt(i)
                if item and item.widget():
                    widget = item.widget()
                    if isinstance(widget, RoomCard):
                        widget.setStyleSheet("""
                            QWidget#RoomCard {
                                background-color: #131313;
                                border-radius: 15px;
                                border: 3px solid #6B3B4A;
                            }
                        """)

        # Выделяем текущую карточку
        self.setStyleSheet("""
            QWidget#RoomCard {
                background-color: #2D2D2D;
                border-radius: 15px;
                border: 3px solid #FDF5E6;
            }
        """)

        super().mousePressEvent(event)
