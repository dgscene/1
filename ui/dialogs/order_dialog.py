from http import client
import customtkinter as ctk
from tkinter import messagebox
from utils import crud


class OrderDialog(ctk.CTkToplevel):
    def __init__(self, parent, title, material=None, order=None, client_name= None):
        super().__init__(parent)
        
        self.result = None  # validate if the user confirmed or cancelled

        self.order = order
        self.material = material
        self.client_name = client_name
        
        self.title(title)        
        
        ctk.CTkLabel(self, text="Order Details", font=("Arial", 25)).pack(pady=20)


        if not order:
            self.load_make_order()
        else:
            self.load_edit_order(order)
        
    def load_make_order(self):
        
       

        # UI components:
        ctk.CTkLabel(self,text=f"Item: {self.material.name}").pack(pady=10)
        ctk.CTkLabel(self, text=f"Price per unit: {self.material.price}").pack(pady=10)
        ctk.CTkLabel(self, text=f"Availible: {self.material.quantity}")
        

        quantity_frame =  ctk.CTkFrame(self)
        quantity_frame.pack(pady=10)
        
        ctk.CTkLabel(quantity_frame, text=f"Quantity: ").pack(side="left", padx=5)
        
        self.quantity_entry = ctk.CTkEntry(quantity_frame, width=100)
        self.quantity_entry.pack(side="right", padx=5)
        
        ctk.CTkButton(self, text="Place Order", fg_color="blue", command=self.on_place_order).pack(pady=20)

    def load_edit_order(self, order):
        
        ctk.CTkLabel(self, text=f"Order ID: {self.order.id}").pack(pady=10)
        ctk.CTkLabel(self, text=f"Order status:").pack(pady=10)
        status_cb = ctk.CTkComboBox(self, values=["pending", "completed", "cancelled"]).set(order.status)
        status_cb.pack(pady=10)
        ctk.CTkButton(self, text="Update", fg_color="blue", command=self.on_update_order)
        



    def on_place_order(self):
        if not self.quantity_entry.get().isdigit():
            messagebox.showwarning("Invalid input", "Please enter a valid quantity.")
            return
        
        quantity = int(self.quantity_entry.get())
        
        if quantity <= 0 and quantity > int(self.material.quantity):
            messagebox.showwarning("Invalid quantity", "Please enter a quantity within the available range.")
            return
        
        if not messagebox.askyesno("Confirm order", f"Order details: {quantity} of {self.material.name}, final price: {quantity * self.material.price}"):
            return
        success = crud.create_order(mat_id=self.material.id, quantity = quantity, client_name=self.client_name)
        # to destroy dialog after placing order 
        
        if not success:
            messagebox.showerror("Order error", "Failed to place the order. Please try again later.")
        else: 
            messagebox.showinfo("Order placed", "Your order has been placed successfully.")
            return
        
        self.destroy()
       
         
        
    
    def on_update_order(self):
        
        if self.status == self.status_cb().get():
            messagebox.showinfo("No changes", "No changes were made to the order status.")
            return
        
        success = crud.update_order(self.order.id, self.status_cb().get())
        
        if not success:
            messagebox.showerror("Update error", "Failed to update the order. Please try again later.")
        else:
            messagebox.showinfo("Order updated", "The order has been updated successfully.")
        self.destroy()
                      
        