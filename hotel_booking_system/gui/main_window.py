from PySide6.QtWidgets import (QMainWindow, QMenuBar, QMenu, QTabWidget,
                                QMessageBox, QWidget, QVBoxLayout, QTableWidget,
                                QTableWidgetItem, QPushButton, QHBoxLayout, QFormLayout,
                                QComboBox, QDateEdit, QLabel, QFrame, QGroupBox, QGridLayout,
                                QStatusBar, QScrollArea, QHeaderView, QDialog)
from PySide6.QtGui import QAction, QFont, QColor
from PySide6.QtCore import Signal as pyqtSignal, QDate, Qt
from datetime import datetime
from services.booking_service import BookingService
from patterns.template import UserManager
from gui.widgets.room_card import RoomCard

class MainWindow(QMainWindow):
    logout_signal = pyqtSignal()

    def __init__(self, user):
        super().__init__()
        self.user = user
        self.booking_service = BookingService()
        self.template = UserManager.get_template(user)
        self.selected_room_id = None

        self.is_admin = user.role.value == 'admin' if hasattr(user.role, 'value') else str(user.role).lower() == 'admin'

        print(f"🔍 Пользователь: {self.user.name}")
        print(f"🔍 Роль: {self.user.role} (тип: {type(self.user.role)})")
        print(f"🔍 is_admin: {self.is_admin}")

        self.init_ui()

    def init_ui(self):
        self.setWindowTitle(f'🏨 ОТЕЛЬ | {self.user.name}')
        self.setGeometry(100, 100, 1400, 900)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #3D1A2C;
            }
            
            /* Меню бар */
            QMenuBar {
                background-color: #131313;
                color: #FDF5E6;
                padding: 10px;
                border-bottom: 2px solid #6B3B4A;
                font-weight: bold;
                font-size: 13px;
            }
            QMenuBar::item {
                padding: 8px 15px;
                background: transparent;
                border-radius: 5px;
            }
            QMenuBar::item:selected {
                background-color: #6B3B4A;
                color: #FDF5E6;
            }
            QMenu {
                background-color: #131313;
                color: #FDF5E6;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                padding: 10px;
            }
            QMenu::item {
                padding: 10px 30px;
                border-radius: 5px;
            }
            QMenu::item:selected {
                background-color: #6B3B4A;
                color: #FDF5E6;
            }
            
            /* Вкладки */
            QTabWidget::pane {
                border: 2px solid #6B3B4A;
                border-radius: 15px;
                background-color: #131313;
                top: -2px;
            }
            QTabBar::tab {
                background-color: #2D2D2D;
                color: #A8BFB8;
                padding: 12px 25px;
                margin: 3px;
                border-radius: 10px 10px 0 0;
                font-weight: bold;
                border: 2px solid transparent;
                min-height: 30px;
            }
            QTabBar::tab:selected {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #6B3B4A, stop:1 #8B4B5A);
                color: #FDF5E6;
                border: 2px solid #6B3B4A;
            }
            QTabBar::tab:hover:!selected {
                background-color: #6B3B4A;
                color: #FDF5E6;
            }
            
            /* ТАБЛИЦЫ */
            QTableWidget {
                background-color: #131313;
                alternate-background-color: #1E1E1E;
                color: #FDF5E6;
                gridline-color: #6B3B4A;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                selection-background-color: #6B3B4A;
                selection-color: #FDF5E6;
            }
            QTableWidget::item {
                padding: 12px;
                border-bottom: 1px solid #6B3B4A;
                min-height: 45px;
                color: #FDF5E6;
            }
            QTableWidget::item:hover {
                background-color: #2D2D2D;
            }
            QHeaderView::section {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #6B3B4A, stop:1 #8B4B5A);
                color: #FDF5E6;
                padding: 15px;
                border: none;
                border-bottom: 2px solid #FDF5E6;
                font-weight: bold;
                font-size: 13px;
                min-height: 50px;
            }
            QHeaderView {
                background-color: #131313;
            }
            
            /* КНОПКИ */
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #6B3B4A, stop:1 #8B4B5A);
                color: #FDF5E6;
                padding: 15px 30px;
                border: none;
                border-radius: 12px;
                font-weight: bold;
                font-size: 13px;
                min-width: 140px;
                min-height: 50px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #8B4B5A, stop:1 #6B3B4A);
            }
            QPushButton:pressed {
                background: #6B3B4A;
            }
            QPushButton:disabled {
                background: #404040;
                color: #808080;
            }
            
            /* ПОЛЯ ВВОДА */
            QComboBox, QDateEdit, QLineEdit {
                padding: 16px;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                background-color: #131313;
                color: #FDF5E6;
                font-size: 13px;
                min-height: 50px;
            }
            QComboBox:focus, QDateEdit:focus, QLineEdit:focus {
                border: 2px solid #FDF5E6;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 8px solid #FDF5E6;
                margin-right: 10px;
            }
            QComboBox QAbstractItemView {
                background-color: #131313;
                color: #FDF5E6;
                selection-background-color: #6B3B4A;
                selection-color: #FDF5E6;
            }
            
            /* Scrollbar */
            QScrollBar:vertical {
                background-color: #131313;
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background-color: #6B3B4A;
                border-radius: 6px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #8B4B5A;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            
            /* Status bar */
            QStatusBar {
                background-color: #131313;
                color: #FDF5E6;
                border-top: 2px solid #6B3B4A;
                font-weight: bold;
                min-height: 35px;
            }
            
            /* Group box */
            QGroupBox {
                background-color: #131313;
                border: 2px solid #6B3B4A;
                border-radius: 10px;
                margin-top: 15px;
                padding-top: 15px;
                font-weight: bold;
                color: #FDF5E6;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 10px;
                color: #FDF5E6;
            }
            
            /* Label */
            QLabel {
                color: #FDF5E6;
            }
            
            /* Frame */
            QFrame {
                background-color: #131313;
                border-radius: 10px;
            }
        """)

        # Меню
        menubar = self.menuBar()

        file_menu = menubar.addMenu('📁 Файл')

        logout_action = QAction('🚪 Выйти из системы', self)
        logout_action.triggered.connect(self.logout)
        file_menu.addAction(logout_action)

        exit_action = QAction('❌ Выход', self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        help_menu = menubar.addMenu('❓ Помощь')
        info_action = QAction('ℹ️ О пользователе', self)
        info_action.triggered.connect(self.show_user_info)
        help_menu.addAction(info_action)

        about_action = QAction('📖 О программе', self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

        # Вкладки
        tabs = QTabWidget()

        tabs.addTab(self.create_rooms_tab(), '🏢 Номера')
        tabs.addTab(self.create_booking_tab(), '📅 Бронирование')

        if self.is_admin:
            tabs.addTab(self.create_all_bookings_tab(), '📋 Все бронирования')
            tabs.addTab(self.create_reports_tab(), '📊 Отчёты')
            tabs.addTab(self.create_users_tab(), '👥 Пользователи')
        else:
            tabs.addTab(self.create_my_bookings_tab(), '👤 Мои бронирования')

        self.setCentralWidget(tabs)

        # Статус бар
        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)
        self.statusBar.showMessage(f'👤 {self.user.name} | Роль: {str(self.user.role).upper()} | Скидка: {self.template.get_discount() * 100}%')


    def get_status_name(self, status):
        names = {
            'available': '✅ Свободен',
            'reserved': '⏳ Забронирован',
            'occupied': '🔴 Занят',
            'maintenance': '🔧 Ремонт'
        }
        return names.get(status, status)

    def add_room(self):
        if not self.is_admin:
            return

        from gui.widgets.add_room_dialog import AddRoomDialog

        dialog = AddRoomDialog(self)

        if dialog.exec() == QDialog.DialogCode.Accepted:
            # Получаем данные из диалога
            room_data = dialog.room_data

            # Добавляем через сервис
            result = self.booking_service.add_room(
                room_number=room_data['room_number'],
                room_type=room_data['type'],
                floor=room_data['floor'],
                price=room_data['price'],
                amenities=room_data['amenities']
            )

            if result['success']:
                QMessageBox.information(
                    self, '✅ Успех',
                    f'Номер {room_data["room_number"]} успешно добавлен!\n\n'
                    f'Тип: {room_data["type"]}\n'
                    f'Этаж: {room_data["floor"]}\n'
                    f'Цена: {room_data["price"]:,.0f} руб.'
                )
                # Обновляем список номеров
                self.load_rooms()

                booking_tab = self.centralWidget().widget(1)  # Вкладка "Бронирование"
                if hasattr(booking_tab, 'load_rooms_to_combo'):
                    booking_tab.load_rooms_to_combo()

            else:
                QMessageBox.critical(self, '❌ Ошибка', result['error'])

    def edit_room(self):
        if not self.is_admin:
            return

        if not hasattr(self, 'selected_room_id') or self.selected_room_id is None:
            QMessageBox.warning(
                self, 'Ошибка',
                'Выберите номер для редактирования!\n\n'
                'Кликните на карточку номера, чтобы выбрать его.'
            )
            return

        if not hasattr(self, 'selected_room_data'):
            QMessageBox.critical(self, 'Ошибка', 'Не удалось получить данные номера!')
            return

        room_data = self.selected_room_data

        # Получаем актуальный статус
        status = room_data.get('status', 'available')
        if hasattr(status, 'value'):
            status = status.value
        elif hasattr(status, 'name'):
            status = status.name.lower()

        # Подготавливаем данные для диалога
        edit_data = {
            'room_number': room_data['room_number'],
            'type': room_data['type'],
            'floor': room_data['floor'],
            'price': room_data['price'],
            'amenities': room_data.get('amenities', ''),
            'status': status
        }

        # Открываем диалог редактирования
        from gui.widgets.edit_room_dialog import EditRoomDialog
        from PySide6.QtWidgets import QDialog

        dialog = EditRoomDialog(edit_data, self)

        if dialog.exec() == QDialog.DialogCode.Accepted:
            updated_data = dialog.updated_data

            # Обновляем через сервис
            result = self.booking_service.update_room(
                room_number=updated_data['room_number'],
                room_type=updated_data['type'],
                floor=updated_data['floor'],
                price=updated_data['price'],
                amenities=updated_data['amenities'],
                status=updated_data['status']
            )

            if result['success']:
                QMessageBox.information(
                    self, '✅ Успех',
                    f'Номер {updated_data["room_number"]} успешно обновлён!\n\n'
                    f'Тип: {updated_data["type"]}\n'
                    f'Этаж: {updated_data["floor"]}\n'
                    f'Цена: {updated_data["price"]:,.0f} руб.\n'
                    f'Статус: {updated_data["status"]}'
                )
                # Сбрасываем выбор
                self.selected_room_id = None
                self.selected_room_data = None
                # Обновляем список номеров
                self.load_rooms()
            else:
                QMessageBox.critical(self, '❌ Ошибка', result['error'])

    def create_booking_tab(self):
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(20)

        header = QLabel('📅 СОЗДАНИЕ БРОНИРОВАНИЯ')
        header.setFont(QFont('Arial', 22, QFont.Bold))
        header.setStyleSheet('color: #FDF5E6;')
        layout.addWidget(header)

        self.availability_label = QLabel('✅ Выберите даты для проверки доступности')
        self.availability_label.setFont(QFont('Arial', 13, QFont.Bold))
        self.availability_label.setAlignment(Qt.AlignCenter)
        self.availability_label.setStyleSheet('color: #A8BFB8; padding: 15px; background-color: #2D2D2D; border-radius: 10px;')
        layout.addWidget(self.availability_label)

        form_panel = QFrame()
        form_panel.setStyleSheet("""
            QFrame {
                background-color: #131313;
                border: 2px solid #6B3B4A;
                border-radius: 15px;
            }
        """)
        form_panel_layout = QVBoxLayout()
        form_panel_layout.setContentsMargins(30, 30, 30, 30)
        form_panel_layout.setSpacing(20)

        form = QFormLayout()
        form.setSpacing(20)
        form.setLabelAlignment(Qt.AlignRight)

        self.room_combo = QComboBox()
        self.room_combo.setMinimumHeight(50)
        self.room_combo.currentIndexChanged.connect(self.calculate_price)
        form.addRow(QLabel('🏢 Номер:'), self.room_combo)

        self.check_in = QDateEdit()
        self.check_in.setDate(QDate.currentDate())
        self.check_in.setCalendarPopup(True)
        self.check_in.setMinimumHeight(50)
        self.check_in.dateChanged.connect(self.calculate_price)
        form.addRow(QLabel('📅 Заезд:'), self.check_in)

        self.check_out = QDateEdit()
        self.check_out.setDate(QDate.currentDate().addDays(1))
        self.check_out.setCalendarPopup(True)
        self.check_out.setMinimumHeight(50)
        self.check_out.dateChanged.connect(self.calculate_price)
        form.addRow(QLabel('📅 Выезд:'), self.check_out)

        self.days_label = QLabel('0 дней')
        self.days_label.setStyleSheet('color: #A8BFB8; font-size: 13px;')
        form.addRow(QLabel('⏱️ Срок:'), self.days_label)

        self.price_label = QLabel('0 руб.')
        self.price_label.setFont(QFont('Arial', 18, QFont.Bold))
        self.price_label.setStyleSheet('color: #A8BFB8; padding: 15px; background-color: #2D2D2D; border-radius: 10px;')
        self.price_label.setAlignment(Qt.AlignCenter)
        form.addRow(QLabel('💰 Итого:'), self.price_label)

        form_panel_layout.addLayout(form)
        form_panel.setLayout(form_panel_layout)
        layout.addWidget(form_panel)

        layout.addSpacing(10)

        self.book_btn = QPushButton('✅ ПОДТВЕРДИТЬ БРОНИРОВАНИЕ')
        self.book_btn.setFont(QFont('Arial', 14, QFont.Bold))
        self.book_btn.setMinimumHeight(55)
        self.book_btn.setCursor(Qt.PointingHandCursor)
        self.book_btn.clicked.connect(self.create_booking)
        layout.addWidget(self.book_btn)

        widget.setLayout(layout)
        self.load_rooms_to_combo()
        return widget

    def load_rooms_to_combo(self):
        try:
            rooms = self.booking_service.get_all_rooms()

            check_in = self.check_in.date().toPython()
            check_out = self.check_out.date().toPython()

            self.room_combo.clear()

            available_count = 0
            for room in rooms:
                is_available = self.booking_service.is_room_available_for_dates(room.id, check_in, check_out)

                if is_available:
                    self.room_combo.addItem(f"🏢 {room.room_number} | {room.type} | {room.price:,.0f} руб.", room.id)
                    available_count += 1

            if self.room_combo.count() == 0:
                self.room_combo.addItem('❌ Нет доступных номеров на выбранные даты', None)
                self.book_btn.setEnabled(False)
            else:
                self.book_btn.setEnabled(True)
                self.calculate_price()

        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось загрузить номера: {e}')
            import traceback
            traceback.print_exc()

    def calculate_price(self):
        try:
            room_id = self.room_combo.currentData()
            if not room_id:
                self.price_label.setText('Нет доступных номеров')
                self.days_label.setText('')
                self.book_btn.setEnabled(False)
                return

            check_in = self.check_in.date().toPython()
            check_out = self.check_out.date().toPython()

            if check_out <= check_in:
                self.price_label.setText('❌ Некорректные даты')
                self.price_label.setStyleSheet('color: #6B3B4A; font-weight: bold; font-size: 18px; padding: 15px; background-color: #FDF5E6; border-radius: 10px;')
                self.days_label.setText('')
                self.book_btn.setEnabled(False)
                return

            is_available = self.booking_service.is_room_available_for_dates(room_id, check_in, check_out)

            if not is_available:
                self.price_label.setText('⛔ Номер занят на выбранные даты')
                self.price_label.setStyleSheet('color: #e74c3c; font-weight: bold; font-size: 18px; padding: 15px; background-color: #FDF5E6; border-radius: 10px;')
                self.book_btn.setEnabled(False)
                return

            days = (check_out - check_in).days
            self.days_label.setText(f'{days} дн.')

            room = self.booking_service.get_room_by_id(room_id)
            if room:
                base_price = room.price * days
                discount = self.template.get_discount()
                total_price = base_price * (1 - discount)

                if discount > 0:
                    self.price_label.setText(f'{total_price:,.0f} руб. (скидка {discount*100}%)')
                else:
                    self.price_label.setText(f'{total_price:,.0f} руб.')

                self.price_label.setStyleSheet('color: #A8BFB8; font-weight: bold; font-size: 18px; padding: 15px; background-color: #2D2D2D; border-radius: 10px;')
                self.book_btn.setEnabled(True)
        except Exception as e:
            self.price_label.setText('Ошибка расчёта')
            self.days_label.setText('')
            self.book_btn.setEnabled(False)

    def create_booking(self):
        try:
            room_id = self.room_combo.currentData()
            if not room_id:
                QMessageBox.warning(self, 'Ошибка', 'Выберите номер')
                return

            check_in = self.check_in.date().toPython()
            check_out = self.check_out.date().toPython()

            result = self.booking_service.create_booking(self.user.id, room_id, check_in, check_out)

            if result['success']:
                QMessageBox.information(self, '✅ Успех', f"Бронирование создано!\n\nНомер: {room_id}\nСумма: {result['price']:,.0f} руб.")
                self.load_rooms()
                self.load_rooms_to_combo()
                self.load_my_bookings()
                self.calculate_price()
            else:
                QMessageBox.critical(self, '❌ Ошибка', result['error'])
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось создать бронирование: {e}')

    def create_my_bookings_tab(self):
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(20)

        header_layout = QHBoxLayout()
        header = QLabel('👤 МОИ БРОНИРОВАНИЯ')
        header.setFont(QFont('Arial', 22, QFont.Bold))
        header.setStyleSheet('color: #FDF5E6;')
        header_layout.addWidget(header)
        header_layout.addStretch()

        refresh_btn = QPushButton('🔄 Обновить')
        refresh_btn.setMaximumWidth(150)
        refresh_btn.clicked.connect(self.load_my_bookings)
        header_layout.addWidget(refresh_btn)

        layout.addLayout(header_layout)

        self.my_bookings_table = QTableWidget()
        self.my_bookings_table.setColumnCount(6)
        self.my_bookings_table.setHorizontalHeaderLabels(['№', 'Номер', 'Заезд', 'Выезд', 'Статус', 'Сумма'])
        self.my_bookings_table.horizontalHeader().setStretchLastSection(True)
        self.my_bookings_table.setAlternatingRowColors(True)
        self.my_bookings_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.my_bookings_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.my_bookings_table.verticalHeader().setVisible(False)
        layout.addWidget(self.my_bookings_table)

        btn_layout = QHBoxLayout()

        if self.is_admin:
            check_in_btn = QPushButton('✅ Заселить')
            check_in_btn.clicked.connect(lambda: self.change_my_status('check_in'))
            btn_layout.addWidget(check_in_btn)

            check_out_btn = QPushButton('🚪 Выселить')
            check_out_btn.clicked.connect(lambda: self.change_my_status('check_out'))
            btn_layout.addWidget(check_out_btn)

        cancel_btn = QPushButton('❌ Отменить')
        cancel_btn.clicked.connect(lambda: self.change_my_status('cancel'))
        btn_layout.addWidget(cancel_btn)

        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        widget.setLayout(layout)
        self.load_my_bookings()
        return widget

    def load_my_bookings(self):
        try:
            bookings = self.booking_service.get_all_bookings()
            if not self.is_admin:
                bookings = [b for b in bookings if b.guest_id == self.user.id]

            rooms = {room.id: room for room in self.booking_service.get_all_rooms()}

            self.my_bookings_table.setRowCount(0)
            self.my_bookings_table.setRowCount(len(bookings))
            for i, booking in enumerate(bookings):
                self.my_bookings_table.setItem(i, 0, QTableWidgetItem(str(booking.id)))

                room = rooms.get(booking.room_id)
                room_number = room.room_number if room else str(booking.room_id)
                self.my_bookings_table.setItem(i, 1, QTableWidgetItem(room_number))

                self.my_bookings_table.setItem(i, 2, QTableWidgetItem(booking.check_in.strftime('%d.%m.%Y')))
                self.my_bookings_table.setItem(i, 3, QTableWidgetItem(booking.check_out.strftime('%d.%m.%Y')))

                # Получаем статус
                status_str = booking.status
                if hasattr(status_str, 'value'):
                    status_str = status_str.value

                status_item = QTableWidgetItem(self.get_booking_status_name(status_str))
                status_item.setTextAlignment(Qt.AlignCenter)
                status_item.setFont(QFont('Arial', 11, QFont.Bold))

                if status_str == 'reserved':
                    status_item.setBackground(QColor('#FDF5E6'))
                    status_item.setForeground(QColor('#131313'))
                elif status_str == 'checked_in':
                    status_item.setBackground(QColor('#A8BFB8'))
                    status_item.setForeground(QColor('#131313'))
                elif status_str == 'checked_out':
                    status_item.setBackground(QColor('#404040'))
                    status_item.setForeground(QColor('#FDF5E6'))
                elif status_str == 'cancelled':
                    status_item.setBackground(QColor('#6B3B4A'))
                    status_item.setForeground(QColor('#FDF5E6'))

                self.my_bookings_table.setItem(i, 4, status_item)
                self.my_bookings_table.setItem(i, 5, QTableWidgetItem(f"{booking.total_price:,.0f} руб."))
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось загрузить бронирования: {e}')
            import traceback
            traceback.print_exc()

    def get_booking_status_name(self, status):
        names = {
            'reserved': '⏳ Забронировано',
            'checked_in': '✅ Заселён',
            'checked_out': '🚪 Выселен',
            'cancelled': '❌ Отменено'
        }
        return names.get(status, status)

    def change_my_status(self, action):
        row = self.my_bookings_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, 'Ошибка', 'Выберите бронирование')
            return

        booking_id = int(self.my_bookings_table.item(row, 0).text())
        result = self.booking_service.change_status(booking_id, action)

        if result['success']:
            QMessageBox.information(self, '✅ Успех', 'Статус изменён')
            self.load_my_bookings()
            self.load_rooms()
        else:
            QMessageBox.critical(self, '❌ Ошибка', result['error'])

    def create_all_bookings_tab(self):
        if not self.is_admin:
            return None

        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(20)

        header = QLabel('📋 ВСЕ БРОНИРОВАНИЯ (АДМИНИСТРАТОР)')
        header.setFont(QFont('Arial', 22, QFont.Bold))
        header.setStyleSheet('color: #FDF5E6;')
        layout.addWidget(header)

        self.all_bookings_table = QTableWidget()
        self.all_bookings_table.setColumnCount(6)
        self.all_bookings_table.setHorizontalHeaderLabels(['№', 'Номер', 'Заезд', 'Выезд', 'Статус', 'Сумма'])
        self.all_bookings_table.horizontalHeader().setStretchLastSection(True)
        self.all_bookings_table.setAlternatingRowColors(True)
        self.all_bookings_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.all_bookings_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.all_bookings_table.verticalHeader().setVisible(False)
        layout.addWidget(self.all_bookings_table)

        btn_layout = QHBoxLayout()

        check_in_btn = QPushButton('✅ Заселить')
        check_in_btn.clicked.connect(lambda: self.change_admin_status('check_in'))
        btn_layout.addWidget(check_in_btn)

        check_out_btn = QPushButton('🚪 Выселить')
        check_out_btn.clicked.connect(lambda: self.change_admin_status('check_out'))
        btn_layout.addWidget(check_out_btn)

        cancel_btn = QPushButton('❌ Отменить')
        cancel_btn.clicked.connect(lambda: self.change_admin_status('cancel'))
        btn_layout.addWidget(cancel_btn)

        refresh_btn = QPushButton('🔄 Обновить')
        refresh_btn.clicked.connect(self.load_all_bookings)
        btn_layout.addWidget(refresh_btn)

        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        widget.setLayout(layout)
        self.load_all_bookings()
        return widget

    def load_all_bookings(self):
        if not self.is_admin:
            return

        try:
            bookings = self.booking_service.get_all_bookings()

            rooms = {room.id: room for room in self.booking_service.get_all_rooms()}

            self.all_bookings_table.setRowCount(0)
            self.all_bookings_table.setRowCount(len(bookings))
            for i, booking in enumerate(bookings):
                self.all_bookings_table.setItem(i, 0, QTableWidgetItem(str(booking.id)))

                room = rooms.get(booking.room_id)
                room_number = room.room_number if room else str(booking.room_id)
                self.all_bookings_table.setItem(i, 1, QTableWidgetItem(room_number))

                self.all_bookings_table.setItem(i, 2, QTableWidgetItem(booking.check_in.strftime('%d.%m.%Y')))
                self.all_bookings_table.setItem(i, 3, QTableWidgetItem(booking.check_out.strftime('%d.%m.%Y')))

                # Получаем статус
                status_str = booking.status
                if hasattr(status_str, 'value'):
                    status_str = status_str.value

                status_item = QTableWidgetItem(self.get_booking_status_name(status_str))
                status_item.setTextAlignment(Qt.AlignCenter)
                status_item.setFont(QFont('Arial', 11, QFont.Bold))

                if status_str == 'reserved':
                    status_item.setBackground(QColor('#FDF5E6'))
                    status_item.setForeground(QColor('#131313'))
                elif status_str == 'checked_in':
                    status_item.setBackground(QColor('#A8BFB8'))
                    status_item.setForeground(QColor('#131313'))
                elif status_str == 'checked_out':
                    status_item.setBackground(QColor('#404040'))
                    status_item.setForeground(QColor('#FDF5E6'))

                self.all_bookings_table.setItem(i, 4, status_item)
                self.all_bookings_table.setItem(i, 5, QTableWidgetItem(f"{booking.total_price:,.0f} руб."))
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось загрузить бронирования: {e}')
            import traceback
            traceback.print_exc()

    def change_admin_status(self, action):
        if not self.is_admin:
            QMessageBox.warning(self, 'Ошибка', 'Только админ может выполнять это действие')
            return

        row = self.all_bookings_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, 'Ошибка', 'Выберите бронирование')
            return

        booking_id = int(self.all_bookings_table.item(row, 0).text())

        bookings = self.booking_service.get_all_bookings()
        current_booking = next((b for b in bookings if b.id == booking_id), None)

        if current_booking:
            status = current_booking.status
            if hasattr(status, 'value'):
                status = status.value
            elif hasattr(status, 'name'):
                status = status.name.lower()

            print(f" Бронь #{booking_id}: текущий статус = {status}")
            print(f" Действие = {action}")

            if action == 'check_out' and status != 'checked_in':
                QMessageBox.warning(
                    self, 'Ошибка',
                    f'Нельзя выселить гостя!\n\n'
                    f'Текущий статус: {status}\n'
                    f'Сначала нужно ЗАСЕЛИТЬ гостя!'
                )
                return

            if action == 'check_in' and status not in ['reserved']:
                QMessageBox.warning(
                    self, 'Ошибка',
                    f'Нельзя заселить гостя!\n\n'
                    f'Текущий статус: {status}'
                )
                return

        result = self.booking_service.change_status(booking_id, action)

        if result['success']:
            QMessageBox.information(self, '✅ Успех', 'Статус изменён')
            self.load_all_bookings()
            self.load_rooms()
        else:
            QMessageBox.critical(self, '❌ Ошибка', result['error'])

    def create_reports_tab(self):
        if not self.is_admin:
            return None

        widget = QWidget()
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet('background-color: #3D1A2C; border: none;')

        content_widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(25)

        header = QLabel('📊 ОТЧЁТЫ И СТАТИСТИКА (АДМИНИСТРАТОР)')
        header.setFont(QFont('Arial', 22, QFont.Bold))
        header.setStyleSheet('color: #FDF5E6;')
        layout.addWidget(header)

        report_panel = QFrame()
        report_panel.setStyleSheet("""
            QFrame {
                background-color: #131313;
                border: 2px solid #6B3B4A;
                border-radius: 15px;
            }
        """)
        report_layout = QGridLayout()
        report_layout.setSpacing(20)

        occupancy_group = QGroupBox('📈 Загрузка номеров')
        occupancy_layout = QVBoxLayout()
        self.occupancy_label = QLabel('0%')
        self.occupancy_label.setFont(QFont('Arial', 32, QFont.Bold))
        self.occupancy_label.setAlignment(Qt.AlignCenter)
        self.occupancy_label.setStyleSheet('color: #FDF5E6; padding: 20px; background-color: #2D2D2D; border-radius: 10px;')
        occupancy_layout.addWidget(self.occupancy_label)
        occupancy_group.setLayout(occupancy_layout)

        revenue_group = QGroupBox('💰 Общая выручка')
        revenue_layout = QVBoxLayout()
        self.revenue_label = QLabel('0 руб.')
        self.revenue_label.setFont(QFont('Arial', 32, QFont.Bold))
        self.revenue_label.setAlignment(Qt.AlignCenter)
        self.revenue_label.setStyleSheet('color: #A8BFB8; padding: 20px; background-color: #2D2D2D; border-radius: 10px;')
        revenue_layout.addWidget(self.revenue_label)
        revenue_group.setLayout(revenue_layout)

        bookings_group = QGroupBox('📅 Всего бронирований')
        bookings_layout = QVBoxLayout()
        self.bookings_count_label = QLabel('0')
        self.bookings_count_label.setFont(QFont('Arial', 32, QFont.Bold))
        self.bookings_count_label.setAlignment(Qt.AlignCenter)
        self.bookings_count_label.setStyleSheet('color: #6B3B4A; padding: 20px; background-color: #FDF5E6; border-radius: 10px;')
        bookings_layout.addWidget(self.bookings_count_label)
        bookings_group.setLayout(bookings_layout)

        avg_group = QGroupBox('📊 Средний чек')
        avg_layout = QVBoxLayout()
        self.avg_check_label = QLabel('0 руб.')
        self.avg_check_label.setFont(QFont('Arial', 32, QFont.Bold))
        self.avg_check_label.setAlignment(Qt.AlignCenter)
        self.avg_check_label.setStyleSheet('color: #FDF5E6; padding: 20px; background-color: #8B4B5A; border-radius: 10px;')
        avg_layout.addWidget(self.avg_check_label)
        avg_group.setLayout(avg_layout)

        report_layout.addWidget(occupancy_group, 0, 0)
        report_layout.addWidget(revenue_group, 0, 1)
        report_layout.addWidget(bookings_group, 1, 0)
        report_layout.addWidget(avg_group, 1, 1)

        report_panel.setLayout(report_layout)
        layout.addWidget(report_panel)

        layout.addSpacing(20)

        generate_btn = QPushButton('🔄 ОБНОВИТЬ ОТЧЁТЫ')
        generate_btn.setFont(QFont('Arial', 14, QFont.Bold))
        generate_btn.setMinimumHeight(55)
        generate_btn.clicked.connect(self.generate_reports)
        layout.addWidget(generate_btn)

        content_widget.setLayout(layout)
        scroll.setWidget(content_widget)

        main_layout = QVBoxLayout()
        main_layout.addWidget(scroll)
        widget.setLayout(main_layout)

        self.generate_reports()
        return widget

    def generate_reports(self):
        if not self.is_admin:
            return

        try:
            bookings = self.booking_service.get_all_bookings()
            rooms = self.booking_service.get_all_rooms()

            def get_status(booking):
                status = booking.status
                if hasattr(status, 'value'):
                    return status.value
                elif hasattr(status, 'name'):
                    return status.name.lower()
                else:
                    return str(status).lower()

            # Загрузка
            occupied = len([r for r in rooms if get_status(r) == 'occupied'])
            occupancy = (occupied / len(rooms) * 100) if rooms else 0
            self.occupancy_label.setText(f'{occupancy:.1f}%')

            active_bookings = [b for b in bookings if get_status(b) != 'cancelled']

            # Выручка только по активным
            revenue = sum(b.total_price for b in active_bookings)
            self.revenue_label.setText(f'{revenue:,.0f} руб.')

            # Общее количество
            self.bookings_count_label.setText(str(len(bookings)))

            # Средний чек
            avg_check = (revenue / len(active_bookings)) if active_bookings else 0
            self.avg_check_label.setText(f'{avg_check:,.0f} руб.')

        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось сгенерировать отчёты: {e}')

    def create_users_tab(self):
        if not self.is_admin:
            return None

        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(20)

        header = QLabel('👥 ПОЛЬЗОВАТЕЛИ (АДМИНИСТРАТОР)')
        header.setFont(QFont('Arial', 22, QFont.Bold))
        header.setStyleSheet('color: #FDF5E6;')
        layout.addWidget(header)

        self.users_table = QTableWidget()
        self.users_table.setColumnCount(6)
        self.users_table.setHorizontalHeaderLabels(['№', 'Имя', 'Логин', 'Email', 'Роль', 'Телефон'])
        self.users_table.horizontalHeader().setStretchLastSection(True)
        self.users_table.setAlternatingRowColors(True)
        self.users_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.users_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.users_table.verticalHeader().setVisible(False)
        layout.addWidget(self.users_table)

        # КНОПКИ
        btn_layout = QHBoxLayout()

        refresh_btn = QPushButton('🔄 Обновить')
        refresh_btn.clicked.connect(self.load_users)
        btn_layout.addWidget(refresh_btn)

        add_user_btn = QPushButton('➕ Добавить пользователя')
        add_user_btn.clicked.connect(self.add_user)
        btn_layout.addWidget(add_user_btn)

        edit_user_btn = QPushButton('✏️ Редактировать')
        edit_user_btn.clicked.connect(self.edit_user)
        btn_layout.addWidget(edit_user_btn)

        delete_user_btn = QPushButton('🗑️ Удалить')
        delete_user_btn.clicked.connect(self.delete_user)
        btn_layout.addWidget(delete_user_btn)

        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        widget.setLayout(layout)
        self.load_users()
        return widget

    def load_users(self):
        """Загрузка всех пользователей"""
        try:
            from database.models import User
            session = self.booking_service.db.session

            users = session.query(User).all()

            self.users_table.setRowCount(0)
            self.users_table.setRowCount(len(users))

            for i, user in enumerate(users):
                self.users_table.setItem(i, 0, QTableWidgetItem(str(user.id)))
                self.users_table.setItem(i, 1, QTableWidgetItem(user.name))
                self.users_table.setItem(i, 2, QTableWidgetItem(user.login))
                self.users_table.setItem(i, 3, QTableWidgetItem(user.email or '-'))

                # Роль с цветом
                role_item = QTableWidgetItem(str(user.role).upper() if hasattr(user.role, 'name') else str(user.role).upper())
                if str(user.role).lower() == 'admin':
                    role_item.setBackground(QColor('#e74c3c'))
                    role_item.setForeground(QColor('white'))
                else:
                    role_item.setBackground(QColor('#27ae60'))
                    role_item.setForeground(QColor('white'))
                role_item.setTextAlignment(Qt.AlignCenter)
                role_item.setFont(QFont('Arial', 11, QFont.Bold))
                self.users_table.setItem(i, 4, role_item)

                self.users_table.setItem(i, 5, QTableWidgetItem(user.phone or '-'))

            session.close()

        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось загрузить пользователей: {e}')
            import traceback
            traceback.print_exc()

    def add_user(self):
        QMessageBox.information(self, 'Инфо', 'Функция добавления пользователя\n(для админа)')

    def edit_user(self):
        row = self.users_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, 'Ошибка', 'Выберите пользователя')
            return

        user_id = self.users_table.item(row, 0).text()
        QMessageBox.information(self, 'Инфо', f'Редактирование пользователя №{user_id}\n(для админа)')

    def delete_user(self):
        row = self.users_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, 'Ошибка', 'Выберите пользователя')
            return

        user_id = self.users_table.item(row, 0).text()
        reply = QMessageBox.question(
            self, 'Подтверждение',
            f'Удалить пользователя №{user_id}?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            QMessageBox.information(self, 'Инфо', f'Пользователь №{user_id} удалён\n(для админа)')

    def show_user_info(self):
        QMessageBox.information(self, 'ℹ️ О пользователе',
            f'👤 Имя: {self.user.name}\n'
            f'🏷️ Роль: {str(self.user.role).upper()}\n'
            f'📧 Логин: {self.user.login}\n'
            f'💰 Скидка: {self.template.get_discount() * 100}%\n'
            f'📋 Макс. бронирований: {self.template.get_max_bookings()}\n'
            f'🔑 Прав администратора: {"Есть" if self.is_admin else "Нет"}')

    def show_about(self):
        QMessageBox.information(self, '📖 О программе',
            '🏨 Система управления отелем\n\n'
            'Версия: 1.0 (Dark Theme)\n'
            'Курсовая работа\n'
            'Специальность: Информационные системы и технологии\n\n'
            'Реализованные паттерны:\n'
            '• Singleton\n'
            '• State\n'
            '• Template Method\n'
            '• Facade')

    def logout(self):
        self.logout_signal.emit()
        self.close()

    def create_rooms_tab(self):
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(20)

        # Заголовок
        header = QLabel('🏢 КАТАЛОГ НОМЕРОВ')
        header.setFont(QFont('Arial', 22, QFont.Bold))
        header.setStyleSheet('color: #FDF5E6;')
        layout.addWidget(header)

        dates_panel = QFrame()
        dates_panel.setStyleSheet("""
            QFrame {
                background-color: #131313;
                border: 2px solid #6B3B4A;
                border-radius: 15px;
                padding: 15px;
            }
        """)
        dates_layout = QFormLayout()
        dates_layout.setSpacing(15)

        # Дата заезда
        self.rooms_check_in = QDateEdit()
        self.rooms_check_in.setDate(QDate.currentDate())
        self.rooms_check_in.setCalendarPopup(True)
        self.rooms_check_in.setMinimumHeight(45)
        self.rooms_check_in.dateChanged.connect(self.load_rooms)
        self.rooms_check_in.setStyleSheet("""
            QDateEdit {
                padding: 12px;
                border: 2px solid #6B3B4A;
                border-radius: 8px;
                background-color: #131313;
                color: #FDF5E6;
                font-size: 13px;
                min-height: 45px;
            }
            QDateEdit:focus {
                border: 2px solid #FDF5E6;
            }
        """)
        dates_layout.addRow(QLabel('📅 Заезд:'), self.rooms_check_in)

        # Дата выезда
        self.rooms_check_out = QDateEdit()
        self.rooms_check_out.setDate(QDate.currentDate().addDays(1))
        self.rooms_check_out.setCalendarPopup(True)
        self.rooms_check_out.setMinimumHeight(45)
        self.rooms_check_out.dateChanged.connect(self.load_rooms)
        self.rooms_check_out.setStyleSheet("""
            QDateEdit {
                padding: 12px;
                border: 2px solid #6B3B4A;
                border-radius: 8px;
                background-color: #131313;
                color: #FDF5E6;
                font-size: 13px;
                min-height: 45px;
            }
            QDateEdit:focus {
                border: 2px solid #FDF5E6;
            }
        """)
        dates_layout.addRow(QLabel('📅 Выезд:'), self.rooms_check_out)

        dates_panel.setLayout(dates_layout)
        layout.addWidget(dates_panel)

        # Индикатор доступности
        self.rooms_availability_label = QLabel('')
        self.rooms_availability_label.setFont(QFont('Arial', 12, QFont.Bold))
        self.rooms_availability_label.setAlignment(Qt.AlignCenter)
        self.rooms_availability_label.setStyleSheet('color: #A8BFB8; padding: 10px;')
        layout.addWidget(self.rooms_availability_label)

        # СКРОЛЛ-ОБЛАСТЬ ДЛЯ КАРТОЧЕК
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                background-color: #3D1A2C;
                border: 2px solid #6B3B4A;
                border-radius: 15px;
                padding: 20px;
            }
            QScrollBar:vertical {
                background-color: #131313;
                width: 14px;
                border-radius: 7px;
                margin: 2px;
            }
            QScrollBar::handle:vertical {
                background-color: #6B3B4A;
                border-radius: 7px;
                min-height: 30px;
            }
        """)

        # Контейнер для карточек
        self.cards_container = QWidget()
        self.cards_container.setStyleSheet("""
            QWidget {
                background-color: #3D1A2C;
            }
        """)

        self.cards_layout = QVBoxLayout()
        self.cards_layout.setSpacing(35)
        self.cards_layout.setContentsMargins(15, 15, 15, 15)
        self.cards_layout.addStretch()
        self.cards_container.setLayout(self.cards_layout)

        scroll.setWidget(self.cards_container)
        layout.addWidget(scroll)

        # Кнопки
        btn_layout = QHBoxLayout()

        if self.is_admin:
            add_btn = QPushButton('➕ Добавить номер')
            add_btn.clicked.connect(self.add_room)
            btn_layout.addWidget(add_btn)

            edit_btn = QPushButton('✏️ Редактировать')
            edit_btn.clicked.connect(self.edit_room)
            btn_layout.addWidget(edit_btn)

        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        widget.setLayout(layout)
        self.load_rooms()
        return widget

    def load_rooms(self):
        try:
            # Очищаем контейнер
            while self.cards_layout.count():
                child = self.cards_layout.takeAt(0)
                if child.widget():
                    child.widget().deleteLater()

            check_in = self.rooms_check_in.date().toPython()
            check_out = self.rooms_check_out.date().toPython()

            if check_out <= check_in:
                self.rooms_availability_label.setText('❌ Дата выезда должна быть позже даты заезда')
                self.rooms_availability_label.setStyleSheet('color: #e74c3c;')
                return

            available_rooms = self.booking_service.get_available_rooms_for_dates(check_in, check_out)
            all_rooms = self.booking_service.get_all_rooms()

            # Обновляем индикатор
            self.rooms_availability_label.setText(f'✅ Найдено {len(available_rooms)} из {len(all_rooms)} доступных номеров')
            self.rooms_availability_label.setStyleSheet('color: #A8BFB8;')

            # Создаём словарь активных бронирований
            bookings = self.booking_service.get_all_bookings()
            active_bookings = {}
            for booking in bookings:
                status_str = booking.status
                if hasattr(status_str, 'value'):
                    status_str = status_str.value
                if status_str in ['reserved', 'checked_in']:
                    active_bookings[booking.room_id] = {
                        'status': status_str,
                        'check_in': booking.check_in,
                        'check_out': booking.check_out
                    }

            for room in available_rooms:
                # Определяем актуальный статус
                if room.id in active_bookings:
                    status = 'available'  # Номер доступен для выбранных дат
                else:
                    status = str(room.status) if hasattr(room.status, '__class__') else room.status

                room_data = {
                    'id': room.id,
                    'room_number': room.room_number,
                    'type': room.type,
                    'floor': room.floor,
                    'price': room.price,
                    'status': status,
                    'amenities': room.amenities or ''
                }

                card = RoomCard(room_data, check_in, check_out)
                card.book_clicked.connect(self.on_room_book_clicked)

                def on_card_clicked(event, r=room):
                    self.selected_room_id = r.id
                    self.selected_room_data = {
                        'id': r.id,
                        'room_number': r.room_number,
                        'type': r.type,
                        'floor': r.floor,
                        'price': r.price,
                        'amenities': r.amenities or '',
                        'status': r.status
                    }

                card.mousePressEvent = on_card_clicked

                self.cards_layout.addWidget(card)

            # Если нет доступных номеров
            if len(available_rooms) == 0:
                no_rooms_label = QLabel('😔 Нет доступных номеров на выбранные даты')
                no_rooms_label.setFont(QFont('Arial', 14, QFont.Bold))
                no_rooms_label.setAlignment(Qt.AlignCenter)
                no_rooms_label.setStyleSheet('color: #e74c3c; padding: 30px; background-color: #131313; border-radius: 15px;')
                self.cards_layout.addWidget(no_rooms_label)

            self.cards_layout.addStretch()

        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось загрузить номера: {e}')
            import traceback
            traceback.print_exc()

    def on_room_book_clicked(self, room_id):
        # Переключаемся на вкладку бронирования
        tabs = self.centralWidget()
        tabs.setCurrentIndex(1)  # Вкладка "Бронирование"

        booking_tab = tabs.widget(1)
        if hasattr(booking_tab, 'load_rooms_to_combo'):
            booking_tab.load_rooms_to_combo()
            # Выбираем нужный номер
            combo = booking_tab.room_combo
            for i in range(combo.count()):
                if combo.itemData(i) == room_id:
                    combo.setCurrentIndex(i)
                    break
