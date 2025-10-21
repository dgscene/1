import customtkinter as ctk
from ui.main_window import MainWindow
from ui.login_window import LoginWindow

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class InventoryApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("IMS")
        
        # set window size 
        self.geometry("900x600")
        self.minsize(800, 500)
        self.maxsize(1200, 800)
  
        self.current_frame = None
        self.show_login()
        

    def show_login(self):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = LoginWindow(self, self.on_login_success)
        self.current_frame.pack(expand=True, fill="both")
        

    def on_login_success(self, username, role):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = MainWindow(self, username, role, self.show_login)
        self.current_frame.pack(expand=True, fill="both")
        

if __name__ == "__main__":
    app = InventoryApp()
    app.mainloop()