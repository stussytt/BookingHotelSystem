-- УДАЛЕНИЕ СУЩЕСТВУЮЩИХ ОБЪЕКТОВ
DROP TYPE IF EXISTS user_role CASCADE;
DROP TYPE IF EXISTS booking_status CASCADE;
DROP TABLE IF EXISTS bookings CASCADE;
DROP TABLE IF EXISTS rooms CASCADE;
DROP TABLE IF EXISTS users CASCADE;

-- 1. ТИПЫ ДАННЫХ ENUM (Паттерн State для статусов)
CREATE TYPE user_role AS ENUM ('guest', 'admin');
CREATE TYPE booking_status AS ENUM ('reserved', 'checked_in', 'checked_out', 'cancelled');

-- 2. ТАБЛИЦА: Пользователи (Паттерн Template Method)
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    role user_role DEFAULT 'guest',
    login VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(256) NOT NULL,
    phone VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Индексы для быстрого поиска
CREATE INDEX idx_users_login ON users(login);
CREATE INDEX idx_users_role ON users(role);

-- 3. ТАБЛИЦА: Номера (Паттерн Prototype для клонирования)
CREATE TABLE rooms (
    id SERIAL PRIMARY KEY,
    room_number VARCHAR(10) UNIQUE NOT NULL,
    type VARCHAR(50) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    capacity INTEGER DEFAULT 2,
    floor INTEGER DEFAULT 1,
    status VARCHAR(20) DEFAULT 'available',
    amenities TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_rooms_status ON rooms(status);
CREATE INDEX idx_rooms_type ON rooms(type);

-- 4. ТАБЛИЦА: Бронирования (Паттерн State)
CREATE TABLE bookings (
    id SERIAL PRIMARY KEY,
    guest_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    room_id INTEGER REFERENCES rooms(id) ON DELETE CASCADE,
    check_in TIMESTAMP NOT NULL,
    check_out TIMESTAMP NOT NULL,
    status booking_status DEFAULT 'reserved',
    total_price DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    -- Проверка: дата выезда позже даты заезда
    CONSTRAINT check_dates CHECK (check_out > check_in)
);

CREATE INDEX idx_bookings_guest ON bookings(guest_id);
CREATE INDEX idx_bookings_room ON bookings(room_id);
CREATE INDEX idx_bookings_status ON bookings(status);

-- 5. ПРЕДСТАВЛЕНИЯ для отчётов (Паттерн Strategy)
-- Отчёт 1: Загрузка номеров
CREATE OR REPLACE VIEW occupancy_report AS
SELECT
    COUNT(*) as total_rooms,
    SUM(CASE WHEN status = 'occupied' THEN 1 ELSE 0 END) as occupied_rooms,
    ROUND(SUM(CASE WHEN status = 'occupied' THEN 1 ELSE 0 END)::NUMERIC /
          NULLIF(COUNT(*), 0) * 100, 2) as occupancy_percentage
FROM rooms;

-- Отчёт 2: Выручка по типам номеров
CREATE OR REPLACE VIEW revenue_by_type AS
SELECT
    r.type,
    COUNT(b.id) as bookings_count,
    SUM(b.total_price) as total_revenue
FROM bookings b
JOIN rooms r ON b.room_id = r.id
WHERE b.status IN ('checked_in', 'checked_out')
GROUP BY r.type;

-- 6. ТЕСТОВЫЕ ДАННЫЕ
-- Пользователи (2 типа: guest и admin)
INSERT INTO users (name, email, role, login, password_hash, phone) VALUES
('Администратор', 'admin@hotel.com', 'admin', 'admin', 'admin123', '+7-900-000-00-01'),
('Иван Петров', 'ivan@mail.ru', 'guest', 'ivan', 'user123', '+7-900-000-00-02'),
('Мария Сидорова', 'maria@mail.ru', 'guest', 'maria', 'user123', '+7-900-000-00-03');

-- Номера (3 типа: Standard, Deluxe, Suite)
INSERT INTO rooms (room_number, type, price, capacity, floor, status, amenities) VALUES
('101', 'Standard', 3000.00, 2, 1, 'available', 'TV, WiFi, Кондиционер'),
('102', 'Standard', 3000.00, 2, 1, 'available', 'TV, WiFi, Кондиционер'),
('103', 'Standard', 3000.00, 2, 1, 'available', 'TV, WiFi, Кондиционер'),
('201', 'Deluxe', 5000.00, 3, 2, 'available', 'TV, WiFi, Mini-bar, Кондиционер'),
('202', 'Deluxe', 5000.00, 3, 2, 'available', 'TV, WiFi, Mini-bar, Кондиционер'),
('301', 'Suite', 8000.00, 4, 3, 'available', 'TV, WiFi, Mini-bar, Jacuzzi, Кондиционер');

-- Бронирования (тестовые данные для демонстрации)
INSERT INTO bookings (guest_id, room_id, check_in, check_out, status, total_price) VALUES
(2, 1, '2026-05-01 14:00:00', '2026-05-05 12:00:00', 'checked_in', 12000.00),
(3, 4, '2026-05-03 14:00:00', '2026-05-07 12:00:00', 'reserved', 20000.00),
(2, 2, '2026-04-15 14:00:00', '2026-04-20 12:00:00', 'checked_out', 15000.00);
