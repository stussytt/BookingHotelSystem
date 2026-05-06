from database.connection import DatabaseManager
from database.models import User

class AuthService:
    
    def __init__(self):
        self.db = DatabaseManager()
    
    def login(self, login, password):
        session = self.db.session
        try:
            print(f" Попытка входа: login={login}")

            user = session.query(User).filter(User.login == login).first()

            if not user:
                print(f"❌ Пользователь не найден")
                return {'success': False, 'error': 'Неверный логин или пароль'}

            print(f"🔑 Введённый пароль: {password}")
            print(f"🔑 Пароль в БД: {user.password_hash}")

            if user.password_hash == password:
                print(f"✅ Вход успешен: {user.name}")
                return {'success': True, 'user': user}

            print(f"❌ Пароль не совпадает")
            return {'success': False, 'error': 'Неверный логин или пароль'}
        except Exception as e:
            print(f"❌ Ошибка входа: {e}")
            return {'success': False, 'error': str(e)}
        finally:
            session.close()

    def register(self, name, email, login, password, role='guest'):
        session = self.db.session
        try:
            # Проверка: существует ли пользователь с таким логином
            existing_user = session.query(User).filter(User.login == login).first()
            if existing_user:
                return {'success': False, 'error': 'Пользователь с таким логином уже существует'}

            # Проверка: существует ли пользователь с таким email
            if email:
                existing_email = session.query(User).filter(User.email == email).first()
                if existing_email:
                    return {'success': False, 'error': 'Пользователь с таким email уже существует'}

            new_user = User(
                name=name,
                email=email,
                login=login,
                password_hash=password,  # Без хеширования
                role=role
            )

            session.add(new_user)
            session.commit()

            print(f"✅ Пользователь зарегистрирован: {login}")
            return {'success': True, 'user_id': new_user.id}

        except Exception as e:
            session.rollback()
            print(f"❌ Ошибка регистрации: {e}")
            return {'success': False, 'error': str(e)}
        finally:
            session.close()
