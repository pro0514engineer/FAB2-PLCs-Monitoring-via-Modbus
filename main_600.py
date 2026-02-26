import tkinter as tk
from pymodbus.client import ModbusSerialClient
import threading
import time
import json
from PIL import Image, ImageTk
import webbrowser
from io import BytesIO
import base64
import os
import sys
import traceback


print("========== APPLICATION START ==========")

# -------------------------
# COLOR CONFIGURATION
# -------------------------
COLORS = {
    "background": "#f0f0f0",
    "panel_bg": "#ffffff",
    "header_bg": "#e0e0e0",
    "text": "#000000",
    "di_text": "#383C64",
    "do_text": "#383C64",
    "led_off": "#64819C",
    "led_on": "#ff2a2a",
    "status_connected": "#00c853",
    "status_disconnected": "#343a35",
    "pause_active": "#388e3c",
    "pause_paused": "#d32f2f"
}

# -------------------------
# EMBED ICON (BASE64)
# -------------------------
print("Loading embedded icon...")
ICON_B64 = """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"""

icon_img = Image.open(BytesIO(base64.b64decode(ICON_B64)))
print("Icon loaded.")

# -------------------------
# LOAD CONFIG
# -------------------------
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return f"{base_path}/{relative_path}"

try:
    print("Loading config.json...")
    with open("config.json") as f:
        config = json.load(f)
    print("Config loaded successfully.")
except Exception:
    print("ERROR loading config.json")
    traceback.print_exc()
    sys.exit()

POLL_RATE = config.get("poll_rate", 0.05)
PLCS = config.get("plcs", [])
WINDOW_TITLE = config.get("window_title", "PLC Monitoring System")

print("Serial config:", config.get("serial"))
print("PLC count:", len(PLCS))

# -------------------------
# MODBUS CLIENT
# -------------------------
try:
    client = ModbusSerialClient(
        port=config["serial"]["port"],
        baudrate=config["serial"]["baudrate"],
        parity=config["serial"]["parity"],
        stopbits=config["serial"]["stopbits"],
        bytesize=config["serial"]["bytesize"],
        timeout=config["serial"]["timeout"]
    )
    print("Modbus client created.")
except Exception:
    print("ERROR creating Modbus client")
    traceback.print_exc()
    sys.exit()

def connect_client():
    if not client.connected:
        print("Attempting Modbus connection...")
        try:
            if client.connect():
                print("Modbus CONNECTED.")
            else:
                print("Modbus connection FAILED.")
        except Exception:
            print("Exception during Modbus connect:")
            traceback.print_exc()

# -------------------------
# WINDOW SETUP
# -------------------------
print("Creating main window...")
root = tk.Tk()
root.title(WINDOW_TITLE)

icon_photo_taskbar = ImageTk.PhotoImage(icon_img.resize((64, 64), Image.Resampling.LANCZOS))
root.iconphoto(True, icon_photo_taskbar)

win_width = 960
win_height = 640
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x_pos = int((screen_width / 2) - (win_width / 2))
y_pos = int((screen_height / 2) - (win_height / 2))
root.geometry(f"{win_width}x{win_height}+{x_pos}+{y_pos}")
root.resizable(False, False)
root.configure(bg=COLORS["background"])
print("Window created successfully.")

# -------------------------
# HELPER: Rounded Rectangle
# -------------------------
def create_rounded_rect(canvas, x1, y1, x2, y2, radius=15, **kwargs):
    return canvas.create_polygon(
        x1+radius, y1,
        x2-radius, y1,
        x2, y1,
        x2, y1+radius,
        x2, y2-radius,
        x2, y2,
        x2-radius, y2,
        x1+radius, y2,
        x1, y2,
        x1, y2-radius,
        x1, y1+radius,
        x1, y1,
        smooth=True,
        **kwargs
    )

# -------------------------
# HEADER
# -------------------------
header_height = 50
header = tk.Frame(root, bg=COLORS["header_bg"], height=header_height)
header.pack(fill="x")
header.pack_propagate(False)

title_label = tk.Label(
    header,
    text=WINDOW_TITLE,
    bg=COLORS["header_bg"],
    fg=COLORS["text"],
    font=("Segoe UI", 16, "bold")
)
title_label.pack(side="left", padx=150)

# -------------------------
# PAUSE / RESUME BUTTON
# -------------------------
is_paused = False
pause_canvas = tk.Canvas(header, width=120, height=35, bg=COLORS["header_bg"], highlightthickness=0)
pause_canvas.pack(side="right", padx=20)
create_rounded_rect(pause_canvas, 0, 0, 120, 35, radius=15, fill=COLORS["pause_active"])
pause_canvas.create_text(60, 18, text="PAUSE", fill=COLORS["text"], font=("Segoe UI", 10, "bold"))

def toggle_pause():
    global is_paused
    is_paused = not is_paused
    print("Pause toggled:", is_paused)
    color = COLORS["pause_paused"] if is_paused else COLORS["pause_active"]
    pause_canvas.delete("all")
    create_rounded_rect(pause_canvas, 0, 0, 120, 35, radius=15, fill=color)
    pause_canvas.create_text(60, 18, text="RESUME" if is_paused else "PAUSE",
                             fill=COLORS["text"], font=("Segoe UI", 10, "bold"))

pause_canvas.bind("<Button-1>", lambda e: toggle_pause())

# -------------------------
# MAIN FRAME
# -------------------------
main_frame = tk.Frame(root, bg=COLORS["background"])
main_frame.pack(fill="both", expand=True)

# -------------------------
# PANEL SETTINGS
# -------------------------
num_cols = len(PLCS)
if num_cols == 0:
    print("WARNING: No PLCs configured!")

h_spacing = 10
led_size = 18
top_margin = 10
bottom_margin = 15
usable_height = win_height - header_height - bottom_margin - 10
panel_height = usable_height
total_spacing = h_spacing * (num_cols - 1) if num_cols > 1 else 0
side_margin = 10
available_width = win_width - (side_margin * 2)
panel_width = int((available_width - total_spacing) / num_cols) if num_cols > 0 else 300
total_group_width = (panel_width * num_cols) + total_spacing
start_x = (win_width - total_group_width) // 2 if num_cols > 0 else 0

# -------------------------
# STORAGE
# -------------------------
plc_status_bar = []
plc_leds = []

print("Creating PLC panels...")

# -------------------------
# CREATE PANELS
# -------------------------
for i, plc_cfg in enumerate(PLCS):
    print(f"Creating panel {i}: {plc_cfg['name']}")

    panel_canvas = tk.Canvas(main_frame, width=panel_width, height=panel_height, bg=COLORS["background"], highlightthickness=0)
    panel_canvas.place(x=start_x + i*(panel_width+h_spacing), y=top_margin)
    create_rounded_rect(panel_canvas, 0, 0, panel_width, panel_height, radius=20, fill=COLORS["panel_bg"])
    frame = tk.Frame(panel_canvas, bg=COLORS["panel_bg"])
    frame.place(x=10, y=10, width=panel_width-20, height=panel_height-20)

    plc_title = tk.Label(frame, text=plc_cfg["name"], bg=COLORS["panel_bg"], fg=COLORS["text"],
                         font=("Segoe UI", 12, "bold"))
    plc_title.pack(pady=(5,2))

    status_bar = tk.Frame(frame, bg=COLORS["led_off"], height=6)
    status_bar.pack(fill="x", pady=(2,8))
    plc_status_bar.append(status_bar)

    total_leds = len(plc_cfg["digital_inputs"]) + len(plc_cfg["digital_outputs"])
    row_height = max(21, (panel_height - 40 - 30*2 - 10 - 30) // total_leds)

    tk.Label(frame, text="DIGITAL INPUTS", bg=COLORS["panel_bg"], fg=COLORS["di_text"],
             font=("Segoe UI", 10, "bold")).pack(pady=(5,10))
    panel_led_list = []

    for di_label in plc_cfg["digital_inputs"]:
        row = tk.Frame(frame, bg=COLORS["panel_bg"], height=row_height)
        row.pack(fill="x")
        row.pack_propagate(False)
        tk.Label(row, text=di_label, bg=COLORS["panel_bg"], fg=COLORS["text"],
                 font=("Segoe UI", 9, "bold")).pack(side="left", padx=0)
        led = tk.Canvas(row, width=led_size, height=led_size, bg=COLORS["panel_bg"], highlightthickness=0)
        circle = led.create_oval(2,2,led_size-2,led_size-2, fill=COLORS["led_off"])
        led.pack(side="right", padx=0)
        panel_led_list.append((led, circle))

    tk.Frame(frame, bg="#444", height=1).pack(fill="x", pady=5)

    tk.Label(frame, text="DIGITAL OUTPUTS", bg=COLORS["panel_bg"], fg=COLORS["do_text"],
             font=("Segoe UI", 10, "bold")).pack(pady=(0,5))

    for do_label in plc_cfg["digital_outputs"]:
        row = tk.Frame(frame, bg=COLORS["panel_bg"], height=row_height)
        row.pack(fill="x")
        row.pack_propagate(False)
        tk.Label(row, text=do_label, bg=COLORS["panel_bg"], fg=COLORS["text"],
                 font=("Segoe UI", 9, "bold")).pack(side="left", padx=0)
        led = tk.Canvas(row, width=led_size, height=led_size, bg=COLORS["panel_bg"], highlightthickness=0)
        circle = led.create_oval(2,2,led_size-2,led_size-2, fill=COLORS["led_off"])
        led.pack(side="right", padx=0)
        panel_led_list.append((led, circle))

    plc_leds.append(panel_led_list)

print("All panels created successfully.")

# -------------------------
# MODBUS POLLING THREAD
# -------------------------
def poll_loop():
    print("Polling thread started.")
    while True:
        if not is_paused:
            connect_client()
            for idx, plc in enumerate(PLCS):
                try:
                    slave = plc["slave_id"]
                    di_count = len(plc["digital_inputs"])
                    do_count = len(plc["digital_outputs"])

                    print(f"Reading PLC {idx} (Slave {slave})")

                    di = client.read_coils(address=plc["di_start"],
                                           count=di_count,
                                           device_id=slave)

                    do = client.read_coils(address=plc["do_start"],
                                           count=do_count,
                                           device_id=slave)  # FIXED HERE

                    if not di.isError() and not do.isError():
                        print(f"PLC {idx} READ SUCCESS")
                        for i in range(di_count):
                            root.after(0, update_plc_led, idx, i, di.bits[i])
                        for i in range(do_count):
                            root.after(0, update_plc_led, idx, i + di_count, do.bits[i])
                        root.after(0, set_plc_connection, idx, True)
                    else:
                        print(f"PLC {idx} READ ERROR")
                        root.after(0, set_plc_connection, idx, False)

                except Exception:
                    print(f"Exception while polling PLC {idx}")
                    traceback.print_exc()
                    root.after(0, set_plc_connection, idx, False)

        time.sleep(POLL_RATE)

def set_plc_connection(plc_index, connected: bool):
    status_color = COLORS["status_connected"] if connected else COLORS["status_disconnected"]
    plc_status_bar[plc_index].config(bg=status_color)
    if not connected:
        reset_plc_leds(plc_index)

def update_plc_led(plc_index, led_index, state: bool):
    canvas, circle = plc_leds[plc_index][led_index]
    canvas.itemconfig(circle, fill=COLORS["led_on"] if state else COLORS["led_off"])

def reset_plc_leds(plc_index):
    for canvas, circle in plc_leds[plc_index]:
        canvas.itemconfig(circle, fill=COLORS["led_off"])

threading.Thread(target=poll_loop, daemon=True).start()

print("Starting Tkinter mainloop...")
root.mainloop()
print("Application closed.")
