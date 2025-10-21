from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, scoped_session, sessionmaker


# url to our db file
DATABASE_URL = 'sqlite:///app.db'

# engine to connect the app to the db. check_same_threads cuz async so u dont get errors when accessing in the bg
engine = create_engine(DATABASE_URL, connect_args={'check_same_thread': False})

# session maker is a factory for new sessions, autoflush and autocommit are false to control transactions manually
SessionLocal = scoped_session(sessionmaker(bind=engine, autoflush=False, autocommit=False))

# base class for our models to inherit from
Base = declarative_base()

