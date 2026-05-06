import customtkinter as ctk
from ui import SpeedTestUI
from speed_test import SpeedTestWorker
from utils import save_history, COLORS
import tkinter as tk
from tkinter import messagebox

class SplashScreen(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.title("Initializing...")
        self.geometry("400x300")
        self.overrideredirect(True)
        self.configure(fg_color=COLORS["bg"])
        
        # Center splash
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - 200
        y = (screen_height // 2) - 150
        self.geometry(f"400x300+{x}+{y}")

        self.label = ctk.CTkLabel(self, text="CYBER-SPEED", font=("Orbitron", 32, "bold"), text_color=COLORS["accent_cyan"])
        self.label.pack(expand=True)
        
        self.loader = ctk.CTkProgressBar(self, width=300, progress_color=COLORS["accent_magenta"])
        self.loader.pack(pady=20)
        self.loader.set(0)
        
        self.status = ctk.CTkLabel(self, text="BOOTING SYSTEM...", font=("Orbitron", 10))
        self.status.pack(pady=(0, 20))

    def update_progress(self, val):
        self.loader.set(val)

class CyberSpeedApp:
    def __init__(self):
        self.splash = SplashScreen()
        self.root = None
        self.worker = None
        self.animate_splash(0)
        self.splash.mainloop()

    def animate_splash(self, val):
        if val <= 1.0:
            self.splash.update_progress(val)
            self.splash.after(30, lambda: self.animate_splash(val + 0.02))
        else:
            self.splash.destroy()
            self.launch_main()

    def launch_main(self):
        self.root = SpeedTestUI()
        # Override start button command
        self.root.start_btn.configure(command=self.run_test)
        self.root.mainloop()

    def run_test(self):
        if self.root.is_testing:
            return
            
        self.root.is_testing = True
        self.root.start_btn.configure(state="disabled", text="TESTING...")
        
        self.worker = SpeedTestWorker(
            callback_progress=self.on_progress,
            callback_complete=self.on_complete,
            callback_error=self.on_error
        )
        self.worker.start()

    def on_progress(self, msg, progress, data=None):
        self.root.after(0, lambda: self.root.update_progress(msg, progress, data))

    def on_complete(self, final_data):
        self.root.is_testing = False
        self.root.current_data.update(final_data)
        
        # Update UI with final values
        self.root.after(0, lambda: self.root.down_card.update_value(final_data["download"]))
        self.root.after(0, lambda: self.root.up_card.update_value(final_data["upload"]))
        self.root.after(0, lambda: self.root.ping_card.update_value(final_data["ping"]))
        self.root.after(0, lambda: self.root.start_btn.configure(state="normal", text="RE-SCAN"))
        self.root.after(0, lambda: self.root.status_label.configure(text="SYSTEM OPTIMAL"))
        
        # Save to history
        save_history(self.root.current_data)

    def on_error(self, err_msg):
        self.root.is_testing = False
        self.root.after(0, lambda: self.root.start_btn.configure(state="normal", text="RETRY"))
        self.root.after(0, lambda: messagebox.showerror("Connection Error", f"Failed to perform test: {err_msg}"))
        self.root.after(0, lambda: self.root.status_label.configure(text="TEST FAILED", text_color=COLORS["error"]))

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    app = CyberSpeedApp()
