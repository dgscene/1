from models.schema import User
from models.base import SessionLocal
def verify_password(password, username):
    session = SessionLocal() # create a new session
    user = session.query(User).filter_by(username=username).first()
    if not user:
        return False
    
    db_password = user.password
    db_role = user.role
    
    session.close()
    # return false if password login dont match, else return role
    if password == db_password:
        return db_role
    return False