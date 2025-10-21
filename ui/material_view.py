from turtle import right
from sqlalchemy import values
import customtkinter as ctk
from sqlalchemy.orm import joinedload
from tkinter import ttk, messagebox
from models.base import SessionLocal
from models.schema import Material, MaterialType
from ui.dialogs.material_dialog import MaterialDialog
from ui.dialogs.order_dialog import OrderDialog
from ui.order_view import OrderView
from utils import crud 



class MaterialView(ctk.CTkFrame):
    def __init__(self, parent, user_role, username):
        super().__init__(parent)
        self.parent = parent
        self.user_role = user_role
        self.username = username
        
        self.label_title = ctk.CTkLabel(self,
                                        text="Materials", 
                                        font=("Arial", 24))
        self.label_title.pack(pady=10)
        
        # controls frame
        
        self.setup_controls()
        self.setup_table()
        # load the data
        
        self.load_types()
        self.load_materials()

        # admin stuff
        if self.user_role == "admin":
            self.setup_admin_buttons()
        
        # user stuff
        if self.user_role == "client":
            self.setup_user_buttons()
            
        # manager stuff:
        if self.user_role == "manager":
            self.setup_manager_buttons()    

        # helper methods
    
    def setup_user_buttons(self):
        frame = ctk.CTkFrame(self)
        frame.pack(pady=10)
        
        ctk.CTkButton(frame, text="Buy", fg_color="lightblue", command=self.place_order).pack(side="left", padx=5)
        ctk.CTkButton(frame, text="My Orders", command=self.view_orders).pack(side="right")
        
    def setup_manager_buttons(self):
        frame = ctk.CTkFrame(self)
        frame.pack(pady=10)
        ctk.CTkButton(frame, text="Buy", fg_color="lightblue", command=self.place_order).pack(side="left", padx=5)
        ctk.CTkButton(frame, text="All orders", command=self.view_orders).pack(side="right")



    def setup_controls(self):
        frame = ctk.CTkFrame(self)
        frame.pack(pady=20)
        
        ctk.CTkLabel(frame, text="Filter by:", font=("Arial", 24)).pack(side="left", padx=5)
        self.type_cb = ctk.CTkComboBox(frame,values=["All types"])
        self.type_cb.pack(side="left", padx=5)
        
        ctk.CTkLabel(frame, text="Sort by:", font=("Arial", 24)).pack(side="left", padx=5)        
        self.sort_cb = ctk.CTkComboBox(frame, values=["Name asc", "Name desc", "ID asc", "ID desc", "Cheaper", "Expensive"])
        self.sort_cb.pack(side="left", padx=5)
        
        ctk.CTkButton(frame, text="Apply", command=self.load_materials).pack(side="right")


    def setup_table(self):
        columns = ["ID", "Name", "Type", "Stock", "Price"]
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        
        for col in columns:
            self.tree.heading(column=col, text=col)
            self.tree.column(column=col, anchor="center")
            
        self.tree.pack(expand=True, fill="both", pady=10)
    

    def setup_admin_buttons(self):
        frame = ctk.CTkFrame(self)
        frame.pack(pady=10)
        ctk.CTkButton(frame, text="Add", command=self.add_material).pack(side="left", padx=5)
        ctk.CTkButton(frame, text="Edit", command = self.edit_material).pack(side="left", padx=5)
        ctk.CTkButton(frame, text="Delete", fg_color="red", command = self.delete_material).pack(side="left", padx=5)
    

    def load_types(self):
            types = crud.get_types()
            values = ["All types"] + [t.name for t in types]
            self.type_cb.configure(values=values)
            self.type_cb.set("All types")
            
    def load_materials(self):
            
            materials = crud.get_materials(filter_type=self.type_cb.get(), sort_option=self.sort_cb.get())
            
            for i in self.tree.get_children():
                self.tree.delete(i)
                
            for m in materials:
                self.tree.insert("", "end", values=(m.id, m.name, m.type.name if m.name else "", m.quantity, float(m.price))) 

    # CRUD
            
    
    def add_material(self):
        dialog = MaterialDialog(self, "Add Material")
        dialog.grab_set()
        dialog.lift()
        dialog.focus()
        self.wait_window(dialog)
        if dialog.result:
            crud.add_material(dialog.result)
            self.load_materials()
         
            
    def edit_material(self):
        selected = self.tree.focus()
        
        if not selected:
            messagebox.showwarning("Select Item", "Please select a material to edit") 
            return
        mat_id = int(self.tree.item(selected, "values")[0])
        
        session = SessionLocal()
        material = session.query(Material).options(joinedload(Material.type)).filter(Material.id == mat_id).first()
        session.close()

        dialog = MaterialDialog(self, "Edit Material", material) 
        dialog.grab_set()
        dialog.lift()
        dialog.focus()
        self.wait_window(dialog)
        
        if dialog.result:
            try:
                crud.edit_material(mat_id, dialog.result)
                self.load_materials
            except Exception as e:
                messagebox.showerror("Error", f"failed to update: {str(e)}")
                
    def delete_material(self):
        selected = self.tree.focus()
        
        if not selected:
            messagebox.showwarning("Select Item", "Please select a material to delete")
            return
        
        if not messagebox.askyesno("Confirm", "Are you sure u wanna delete ts"):
            return
        
        mat_id = int(self.tree.item(selected,"values")[0])
        result = crud.delete_material(mat_id)
        self.load_materials()
        if result:
            messagebox.showinfo("Success", "Material successfully has been deleted")
        else:
            messagebox.showerror("Error", "Material hasn't been deleted fsr")
    
    def place_order(self):
        
        selected = self.tree.focus()
        
        if not selected:
            messagebox.showwarning("Select","Select an item to buy")
            return
        
        mat_id = int(self.tree.item(selected, "values")[0])
        
        session = SessionLocal()
        material = session.get(Material, mat_id)

        dialog = OrderDialog(self, "Place Order", material, client_name=self.username)
        dialog.grab_set()
        dialog.lift()
        dialog.focus()
        self.wait_window(dialog)
        
        if dialog.result:
            return        messagebox.showinfo("Success", "Order placed successfully")
        
        
    def view_orders(self):
        win = ctk.CTkToplevel(self)
        win.title("My Orders" if self.user_role == "client" else "All Orders")
        win.geometry('1000x600')

        view = OrderView(win, self.user_role, self.username)
        view.pack(expand=True, fill="both")

        
        view.lift()
        view.focus()
            
            
        


        

        