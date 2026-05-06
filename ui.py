import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
from utils import COLORS, get_network_info, export_as_pdf, export_as_txt, save_history
import tkinter as tk
from PIL import Image, ImageTk

class SpeedGraph:
    def __init__(self, master):
        self.figure = Figure(figsize=(5, 3), dpi=100, facecolor=COLORS["bg"])
        self.ax = self.figure.add_subplot(111)
        self.ax.set_facecolor(COLORS["bg"])
        self.ax.tick_params(colors=COLORS["text"], labelsize=8)
        for spine in self.ax.spines.values():
            spine.set_color(COLORS["grid"])
        
        self.x_data = []
        self.y_data = []
        self.line, = self.ax.plot([], [], color=COLORS["accent_cyan"], linewidth=2)
        self.canvas = FigureCanvasTkAgg(self.figure, master=master)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def update(self, val):
        self.x_data.append(len(self.x_data))
        self.y_data.append(val)
        if len(self.x_data) > 20:
            self.x_data.pop(0)
            self.y_data.pop(0)
        
        self.line.set_data(self.x_data, self.y_data)
        self.ax.relim()
        self.ax.autoscale_view()
        self.canvas.draw()

class StatsCard(ctk.CTkFrame):
    def __init__(self, master, label, value, unit, color):
        super().__init__(master, fg_color=COLORS["card"], corner_radius=15, border_width=1, border_color=COLORS["grid"])
        self.label = ctk.CTkLabel(self, text=label, font=("Orbitron", 12), text_color=COLORS["text"])
        self.label.pack(pady=(10, 0))
        
        self.value_label = ctk.CTkLabel(self, text=value, font=("Orbitron", 24, "bold"), text_color=color)
        self.value_label.pack(pady=5)
        
        self.unit_label = ctk.CTkLabel(self, text=unit, font=("Orbitron", 10), text_color=COLORS["text"])
        self.unit_label.pack(pady=(0, 10))

    def update_value(self, val):
        self.value_label.configure(text=f"{val:.2f}" if isinstance(val, float) else val)

class SpeedTestUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("CYBER-SPEED TEST v1.0")
        self.geometry("1000x700")
        self.configure(fg_color=COLORS["bg"])
        
        self.current_data = {"download": 0, "upload": 0, "ping": 0}
        self.is_testing = False
        
        self.setup_ui()
        self.load_network_data()

    def setup_ui(self):
        # Grid layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Header Info
        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.grid(row=0, column=0, columnspan=2, padx=20, pady=20, sticky="ew")
        
        self.isp_label = ctk.CTkLabel(self.header, text="ISP: Loading...", font=("Orbitron", 14), text_color=COLORS["accent_cyan"])
        self.isp_label.pack(side="left", padx=10)
        
        self.ip_label = ctk.CTkLabel(self.header, text="IP: 0.0.0.0", font=("Orbitron", 14), text_color=COLORS["accent_magenta"])
        self.ip_label.pack(side="right", padx=10)

        # Main Gauge Area
        self.center_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.center_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        
        self.gauge_label = ctk.CTkLabel(self.center_frame, text="00.0", font=("Orbitron", 80, "bold"), text_color=COLORS["accent_cyan"])
        self.gauge_label.pack(expand=True)
        
        self.status_label = ctk.CTkLabel(self.center_frame, text="READY TO SCAN", font=("Orbitron", 16), text_color=COLORS["text"])
        self.status_label.pack(pady=10)
        
        self.progress_bar = ctk.CTkProgressBar(self.center_frame, orientation="horizontal", height=10, progress_color=COLORS["accent_magenta"])
        self.progress_bar.set(0)
        self.progress_bar.pack(fill="x", padx=50, pady=20)

        self.start_btn = ctk.CTkButton(self.center_frame, text="INITIATE TEST", font=("Orbitron", 18, "bold"), 
                                       fg_color=COLORS["accent_cyan"], text_color=COLORS["bg"], 
                                       hover_color=COLORS["accent_magenta"], height=50, width=200,
                                       command=self.start_test_click)
        self.start_btn.pack(pady=20)

        # Right Side Graph
        self.graph_frame = ctk.CTkFrame(self, fg_color=COLORS["card"], corner_radius=15, border_width=1, border_color=COLORS["grid"])
        self.graph_frame.grid(row=1, column=1, padx=20, pady=10, sticky="nsew")
        ctk.CTkLabel(self.graph_frame, text="LIVE DATA STREAM", font=("Orbitron", 12), text_color=COLORS["accent_cyan"]).pack(pady=10)
        self.graph = SpeedGraph(self.graph_frame)

        # Bottom Stats
        self.bottom_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.bottom_frame.grid(row=2, column=0, columnspan=2, padx=20, pady=20, sticky="ew")
        
        self.ping_card = StatsCard(self.bottom_frame, "LATENCY", "0", "ms", COLORS["accent_cyan"])
        self.ping_card.pack(side="left", expand=True, padx=10, fill="both")
        
        self.down_card = StatsCard(self.bottom_frame, "DOWNLOAD", "0.00", "Mbps", COLORS["accent_cyan"])
        self.down_card.pack(side="left", expand=True, padx=10, fill="both")
        
        self.up_card = StatsCard(self.bottom_frame, "UPLOAD", "0.00", "Mbps", COLORS["accent_magenta"])
        self.up_card.pack(side="left", expand=True, padx=10, fill="both")

        # Export Buttons
        self.export_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.export_frame.grid(row=3, column=0, columnspan=2, pady=(0, 20))
        
        self.pdf_btn = ctk.CTkButton(self.export_frame, text="EXPORT PDF", width=120, fg_color=COLORS["grid"], command=lambda: self.export("pdf"))
        self.pdf_btn.pack(side="left", padx=5)
        
        self.txt_btn = ctk.CTkButton(self.export_frame, text="EXPORT TXT", width=120, fg_color=COLORS["grid"], command=lambda: self.export("txt"))
        self.txt_btn.pack(side="left", padx=5)

    def load_network_data(self):
        info = get_network_info()
        self.isp_label.configure(text=f"ISP: {info['isp']}")
        self.ip_label.configure(text=f"IP: {info['ip']}")
        self.current_data["isp"] = info['isp']
        self.current_data["ip"] = info['ip']

    def start_test_click(self):
        if self.is_testing: return
        # Logic to start thread will be in main.py
        pass

    def update_progress(self, msg, progress, data=None):
        self.status_label.configure(text=msg.upper())
        self.progress_bar.set(progress)
        
        if data:
            if "ping" in data:
                self.ping_card.update_value(data["ping"])
            if "download" in data:
                self.down_card.update_value(data["download"])
                self.gauge_label.configure(text=f"{data['download']:.1f}")
                self.graph.update(data["download"])
            if "upload" in data:
                self.up_card.update_value(data["upload"])
                self.gauge_label.configure(text=f"{data['upload']:.1f}")
                self.graph.update(data["upload"])

    def export(self, fmt):
        if self.current_data["download"] == 0:
            return
        if fmt == "pdf":
            export_as_pdf(self.current_data)
        else:
            export_as_txt(self.current_data)
        self.status_label.configure(text=f"EXPORTED AS {fmt.upper()}")
