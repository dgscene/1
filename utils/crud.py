from re import S
from sqlalchemy.orm import joinedload
from models.base import SessionLocal
from models.schema import Material, MaterialType, Order, User

def get_materials(filter_type=None, sort_option=None):
    # Retrieve materials from the database with optional filtering and sorting
    
    session = SessionLocal()
    q = session.query(Material).join(MaterialType).options(joinedload(Material.type))
    
    # filter by
    if filter_type and filter_type != "All types":
        q = q.filter(MaterialType.name == filter_type)




    # getting sort option
    
    mapping = {
        "Name asc": Material.name.asc(),
        "Name desc": Material.name.desc(),
        "ID asc": Material.id.asc(),
        "ID desc":Material.id.desc(),
        "Cheaper":Material.price.asc(),
        "Expensive":Material.price.desc()
        }
    
    if sort_option in mapping:
        q = q.order_by(mapping[sort_option])

    result = q.all()
    session.close()
    
    return result

def get_types():
    
    session = SessionLocal()
    types = session.query(MaterialType).all()
    session.close()
    return types

def add_material(data):
    session = SessionLocal()
    
    #looking for a material type
    mtype = session.query(MaterialType).filter_by(name=data["type_name"]).first()
    
    if not mtype:
        mtype = MaterialType(name=data["type_name"])
        session.add(mtype)
        session.commit()
        
    # new material

    new_material = Material(name=data["name"],
                            quantity=data["quantity"],
                            price=data["price"],
                            type_id=mtype.id)
    
    session.add(new_material)
    session.commit()
    session.close()
    

def edit_material(mat_id, data):
    session = SessionLocal()
    
    material = session.get(Material, mat_id)
    
    if not material:
        return False
    
    # checking if the mtype exists
    
    mtype = session.query(MaterialType).filter_by(name=data["type_name"]).first()
    
    if not mtype:
        mtype = MaterialType(name=data["type_name"])
        session.add(mtype)
        session.commit()
        
    material.name = data["name"]
    material.quantity = data["quantity"]
    material.type_id = mtype.id
    material.price = data["price"]
    
    session.commit()
    session.close()
    return True

def delete_material(mat_id):
    session = SessionLocal()
    
    material = session.get(Material, mat_id)
    
    if material:
        session.delete(material)
        session.commit()
        success = True
    else:
        success = False
    session.close()
    
    return success

def create_order(client_name, mat_id, quantity):
    session = SessionLocal()
    
    material = session.get(Material, mat_id)
    if not material:
        session.close()
        return False
    
    if material.quantity < quantity:
        session.close()
        return False

    client_id = session.query(User).filter_by(username=client_name).first().id

    
    new_order = Order(client_id = client_id,
                      quantity = quantity,
                      material_id = mat_id,
                      total_price = int(material.price) * quantity
                      )
    updated_stock = material.quantity - quantity
    material.quantity = updated_stock

    try: 
        session.add(new_order)
        session.commit()
        result = True
    except:
        session.rollback()
        result = False
    
    session.close()
    return result


def get_orders(client_name, status_option= None, order_option = None):
    session = SessionLocal()
    
    client = session.query(User).filter_by(username=client_name).first()
    q = session.query(Order).options(joinedload(Order.material), joinedload(Order.client))
    
    
    if client.role == "client":
        q = q.filter(Order.client_id == client.id)    
    if status_option and status_option != "All":
        q = q.filter(Order.status == status_option)
    
    mapping = {
        "ID asc": Order.id.asc(),
        "ID desc": Order.id.desc(),
        "Recent": Order.created_at.desc(),
        "Older": Order.created_at.asc()
        }
    if order_option in mapping:
        orders = q.order_by(mapping[order_option]).all()
    else:
        orders = q.order_by(Order.created_at.desc()).all()   

    session.close()
    
    return orders


def update_order(order_id, new_status):
    session = SessionLocal()
    
    order = session.get(Order, order_id)
    
    if order:
        order.status = new_status
        session.commit()
        session.close()

        return True
    else:
        return False


def delete_order(order_id):
    session = SessionLocal()
    order = session.get(Order, order_id)
    
    if order:
        session.delete(order)
        session.commit()
        session.close()
        return True
    else: 
        return False

    
