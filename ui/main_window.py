import customtkinter as ctk
from models.schema import Material
from ui.material_view import MaterialView
from ui.order_view import OrderView

class MainWindow(ctk.CTkFrame):
    def __init__(self, parent, username, user_role, on_logout_callback=None):
        super().__init__(parent)
        self.parent = parent
        self.username = username
        self.user_role = user_role
        self.on_logout_callback = on_logout_callback
        
        self.label_title = ctk.CTkLabel(self,
                                    text=f"Welcome, {self.username}!",
                                    font=("Arial", 24)
                                    )
        self.label_title.pack(pady=(20))
        
        self.label_subtitile = ctk.CTkLabel(self,
                                    text=f"You're currently logged in as a {self.user_role}.",
                                    font=("Arial", 16)
                                    )
        self.label_subtitile.pack(pady=(10,20))
        
        # buttons layout
        self.button_frame = ctk.CTkFrame(self)
        self.button_frame.pack(pady=(30))
        
        self.build_buttons()
        
                
        self.btn_logout = ctk.CTkButton(self, 
                                           text="Logout",
                                           command=self.handle_logout)
        self.btn_logout.pack(pady=(50,10))
        


        self.pack(expand=True, fill="both")
        
    def build_buttons(self):
        if self.user_role == "client":
            ctk.CTkButton(self.button_frame, 
                          text="Your orders",
                          command=self.open_orders).pack(pady=5)
            ctk.CTkButton(self.button_frame,
                          text="View goods",
                          command=self.open_materials).pack(pady=5)
        elif self.user_role == "manager":
            ctk.CTkButton(self.button_frame,
                          text="All orders",
                          command=self.open_orders).pack(pady=5)
            ctk.CTkButton(self.button_frame,
                          text="All Goods",
                          command=self.open_materials).pack(pady=5)
        elif self.user_role == "admin":
            ctk.CTkButton(self.button_frame,
                          text="Manage Orders",
                          command=self.open_orders).pack(pady=5)
            ctk.CTkButton(self.button_frame,
                          text="Manage Materials", 
                          command=self.open_materials).pack(pady=5)
        
            
        else:
            print("xswl")
        
    
    def dummmy_action(self):
        pass
    

    def handle_logout(self):
        if self.on_logout_callback:
            self.on_logout_callback()
    
    def open_materials(self):
        # open a new window with material view
        win = ctk.CTkToplevel(self)
        win.title("Materials")
        win.geometry("1000x700")
        win.minsize(600, 400)
        win.maxsize(1200, 900)
       
        view = MaterialView(win, user_role = self.user_role, username=self.username)
        view.grab_set()
        view.lift()
        view.focus()
        view.pack(expand=True, fill="both")
        
    def open_orders(self):
        win = ctk.CTkToplevel(self)
        win.title("Orders")
        win.geometry("1000x700")
        win.minsize(600, 400)
        win.maxsize(1200, 900)
        

        view = OrderView(win, user_role = self.user_role, username = self.username)
        view.grab_set()
        view.lift()
        view.focus()
        view.pack(expand=True, fill="both")