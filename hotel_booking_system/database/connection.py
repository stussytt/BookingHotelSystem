from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from config import Config
from patterns.singleton import Singleton

class DatabaseManager(Singleton):
    _engine = None
    _session_factory = None

    def __init__(self):
        if self._engine is None:
            self._engine = create_engine(
                Config.DATABASE_URL,
                echo=False,
                pool_pre_ping=True
            )
            self._session_factory = scoped_session(sessionmaker(bind=self._engine))

    @property
    def engine(self):
        return self._engine

    @property
    def session(self):
        return self._session_factory()

    def create_tables(self):
        from database.models import Base
        Base.metadata.create_all(self._engine)
