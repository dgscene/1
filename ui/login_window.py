import customtkinter as ctk
from tkinter import messagebox
from utils.auth import verify_password


class LoginWindow(ctk.CTkFrame):
    # parent  - the main app window, on_login_callback - function to call on successful login
    def __init__(self,parent, on_login_callback):
        super().__init__(parent)
       
        # saves to be reused later
        self.parent = parent
        self.on_login_callback = on_login_callback

        self.label_title = ctk.CTkLabel(self, text="Login", font=("Inter", 22, "bold"))
        self.label_title.pack(pady=20)
        
        # username entry
        self.label_user = ctk.CTkLabel(self, text="Username:")
        self.label_user.pack(pady=(10,0)) # pack serves to place the element in the window, pady is padding on y axis
        
        self.entry_user = ctk.CTkEntry(self, width=200)
        self.entry_user.pack(pady=10)
        
        # password entry
        self.label_pass = ctk.CTkLabel(self, text="Password:")
        self.label_pass.pack(pady=(20,0))
        
        self.entry_pass = ctk.CTkEntry(self, show="*", width=200)
        self.entry_pass.pack(pady=10)
        
        # login btn
        self.btn_login = ctk.CTkButton(self, text="Login", command = self.handle_login)
        self.btn_login.pack(pady=(15,5))
        
        self.pack(expand=True, fill="both")                                                                               # self.pack means pack this frame into the parent window, expand true means take all available space
        
    def handle_login(self):
        username = self.entry_user.get().strip() # strip to remove extra spaces get to get text
        password = self.entry_pass.get().strip()
        if username == "" or password == "":
            messagebox.showwarning("Missing info", "Please enter both username and password.")
        else:
            if not verify_password(password, username):
                messagebox.showerror("Login error", "Given credentials are incorrect")
            else:
                self.on_login_callback(username, verify_password(password, username)) # call the callback with the user role)
                