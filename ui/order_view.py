from sqlalchemy import values
import customtkinter as ctk 
from tkinter import ttk
from sqlalchemy.orm import joinedload
from models.base import SessionLocal
from models.schema import Order, Material, User
from ui.dialogs.order_dialog import OrderDialog
from utils import crud


class OrderView(ctk.CTkFrame):
    def __init__(self, parent, user_role, username):
        super().__init__(parent)
        
        self.parent = parent
        self.user_role  = user_role
        self.username = username
        
        
        self.load_filters()
        self.load_table()
        self.load_buttons()
        self.load_orders()

        

    
    def load_filters(self):
        control_frame = ctk.CTkFrame(self)
        control_frame.pack(pady=10)
        
        ctk.CTkLabel(control_frame, text="Status: ").pack(side="left", padx=5)
        self.status_cb = ctk.CTkComboBox(control_frame, values=["All", "pending", "completed", "cancelled"])
        self.status_cb.pack(side="left", padx=5)
        
        self.sort_order_cb = ctk.CTkComboBox(control_frame, values=["ID asc", "ID desc", "Recent", "Older"])
        self.sort_order_cb.pack(side="left", padx=5)
        
        ctk.CTkButton(control_frame, text="Apply", command=self.load_orders).pack(side="right")
        

    def load_table(self):
        
        columns=["ID", "Buyer", "Material", "Quantity", "Total Price", "Status", "Created At"]

        self.orders_table = ttk.Treeview(self, columns=columns, show="headings")
        
        for col in columns:
            self.orders_table.heading(col, text=col)
            self.orders_table.column(col, anchor="center")
            
        self.orders_table.pack(expand=True, fill="both", pady=10)
        
    
    def load_orders(self):
        orders = crud.get_orders(self.username, self.status_cb.get(), self.sort_order_cb.get())

        for item in self.orders_table.get_children():
            self.orders_table.delete(item)

        if orders:
            for o in orders:
                self.orders_table.insert("", "end", values=[
                    o.id,
                    o.client.username if o.client else "",
                    o.material.name if o.material else "",
                    o.quantity,
                    o.total_price,
                    o.status,
                    o.created_at])
        
        
    def load_buttons(self):
        if self.user_role == "client":
            frame = ctk.CTkFrame(self)
            frame.pack(pady=10)
            
            ctk.CTkButton(frame, text="Place order", command=self.place_order).pack(side="left", padx=5)
        elif self.user_role == "manager" or self.user_role == "admin":
            frame = ctk.CTkFrame(self)
            frame.pack(pady=10)
            
            ctk.CTkButton(frame, text="Update order", command=self.update_order).pack(side="left", padx=5)
    
