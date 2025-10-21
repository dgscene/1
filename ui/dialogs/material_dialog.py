import customtkinter as ctk
from tkinter import messagebox 


class MaterialDialog(ctk.CTkToplevel):
    def __init__(self,parent, title, material=None):
        super().__init__(parent)
        self.material = material
        self.title(title)
        self.result = None # validate if the user confirmed or cancelled
        self.material = material # if editing, material will be passed
        
        # ui name field
        ctk.CTkLabel(self,text="Name: ").pack(pady=(15, 0))
        self.entry_name = ctk.CTkEntry(self, width=200)
        self.entry_name.pack(pady=5)
        
        # ui type field
        ctk.CTkLabel(self, text="Type: ").pack(pady=(15,0))
        self.entry_type = ctk.CTkEntry(self, width = 200)
        self.entry_type.pack(pady=5)

        # ui quantity field
        ctk.CTkLabel(self, text="Quantity: ").pack(pady=(15, 0))
        self.entry_quantity = ctk.CTkEntry(self, width=200)
        self.entry_quantity.pack(pady=5)
        

        # ui price field
        ctk.CTkLabel(self, text="Price: ").pack(pady=(15, 0))
        self.entry_price = ctk.CTkEntry(self, width =200)
        self.entry_price.pack(pady=5)
        
        ctk.CTkButton(self, text="Save", command=self.on_save).pack(pady=15)
        
        
        
        #for editing:
        if material:
            self.entry_name.insert(0, material.name)
            self.entry_type.insert(0, material.type.name if material.type else "") # relationships
            self.entry_quantity.insert(0, str(material.quantity)) # entries only accept strings
            self.entry_price.insert(0, str(material.price))
            
        self.center_window(parent)
        
    def center_window(self, parent):
        #center the dialog over the parent window
        self.update_idletasks() # forces tkinter to finish any pending tasks so we get the correct dimensions
        x = parent.winfo_rootx() + parent.winfo_width() // 2 - self.winfo_width() // 2
        y = parent.winfo_rooty() + parent.winfo_height() // 2 - self.winfo_width() // 2
        
    def on_save(self):
        name = self.entry_name.get().strip()
        type_name = self.entry_type.get().strip()
        quantity = self.entry_quantity.get().strip()
        price = self.entry_price.get().strip()
        
        if not name or not type_name or not quantity or not price:
            messagebox.showerror("Error!", "All fields are required.")
            return
       
        if not quantity.isdigit():
            messagebox.showerror("Error!", "Quantity field should be a number")
            return
        
        try:
            price = float(price)
            
        except ValueError:
            messagebox.showerror("Error!","Price should be a number")
            return
        
        self.result = {
            "name": name,
            "type_name": type_name,
            "quantity": int(quantity),
            "price": price}
        self.destroy()
        

        