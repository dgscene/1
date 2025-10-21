from models.base import engine, Base, SessionLocal
from models.schema import User, Order, Material, MaterialType

def seed():
    Base.metadata.create_all(engine) # create tables if they dont exist
    session = SessionLocal()
    if session.query(User).first(): # if users exist, assume db is seeded
        session.close()
        return
    
    # create material types
    t1 = MaterialType(name='Wood')
    t2 = MaterialType(name='Metal')
    t3 = MaterialType(name='Plastic')
    
    # commit types first to get their ids
    session.add_all([t1, t2, t3])
    session.commit()
    

    # create materials, type_id is foreign key to MaterialType 
    m1 = Material(name='Pine Wood', quantity = 100, price =3.00 , type_id = t1.id)
    m2 = Material(name='Chrome Steel', quantity =50, price = 10.00, type_id = t2.id)
    m3 = Material(name='Polyester', quantity = 150, price = 2.00, type_id = t3.id)
    
    session.add_all([m1, m2, m3])
    session.commit()
    

    # create users
    u1 = User(username = 'client1', password ='123', role = 'client')
    u2 = User(username = 'manager1',password ='123', role = 'manager')
    u3 = User(username = 'admin1', password ='123', role = 'admin')
    
    session.add_all([u1, u2, u3])
    session.commit()
    
    # create orders


   # session.add_all([o1, o2])
   # session.commit()
    
    session.close()
    
    # can run from terminal to seed db
if __name__ == '__main__':
    seed()
    print("Database seeded successfully.")