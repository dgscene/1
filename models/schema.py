from email.mime import base
from sqlalchemy import DECIMAL, Column, Integer, String, DateTime, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base

    
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username= Column(String(50), unique=True, nullable=False)
    password = Column(String(256), nullable=False)
    role = Column(String(20), nullable=False) # client, manager, admin
    
    # relationships, back_populates to link both sides of the relationship. in simple terms, it allows us to access related objects easily
    orders = relationship('Order', back_populates='client')
    
class Order(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True)
    quantity = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)
    total_price = Column(DECIMAL(10,2), nullable=False)
    status = Column(String, nullable=False, default='pending') # pending, completed, cancelled
    
    
    #fks and relationships
    client_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    material_id = Column(Integer, ForeignKey('materials.id'), nullable=False)
    
    client = relationship('User', back_populates='orders')
    material = relationship('Material', back_populates='orders')
    
class Material(Base):
    __tablename__ = 'materials'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=True)
    price = Column(Numeric(10,2), nullable=True) # price per unit if 0 then material isnt for sale
    
    #relationships
    type_id = Column(Integer, ForeignKey('materialtypes.id'), nullable=False)
    type = relationship('MaterialType', back_populates='materials')
    orders = relationship('Order', back_populates='material')
    
    def __repr__(self):
        return f"<Material(id={self.id}, name='{self.name}', type='{self.type.name if self.type else None}', quantity={self.quantity}, price={self.price})>"
    

class MaterialType(Base):
    __tablename__ = 'materialtypes'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    #relationships
    materials = relationship('Material', back_populates='type')    