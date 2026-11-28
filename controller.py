#!/usr/bin/env python3
import serial
import subprocess
import serial.tools.list_ports
import ttkbootstrap as tk
import threading

PORT = None
BAUDRATE = 9600
ser = None

stop_event = threading.Event()

U_num = "103"
D_num = "108"
L_num = "105"
R_num = "106"
E_num = "28"

button_text = "Connect"
message = ""


def key_press(code):
    subprocess.run(["ydotool", "key", f"{code}:1"])
    subprocess.run(["ydotool", "key", f"{code}:0"])


def find_port():
    global PORT

    PORT = None

    for port in serial.tools.list_ports.comports():
        if (
            "Arduino" in port.description
            or "CH340" in port.description
            or "USB Serial" in port.description
        ):
            PORT = str(port.device)
            break

    return PORT


def check_controller():

    old_port = PORT
    find_port()

    if PORT is None:
        button.config(state="disabled")
        label.config(text="No Controller Found")

    else:
        button.config(state="normal")

        if old_port is None:
            label.config(text="Controller Found")

    window.after(1000, check_controller)


def connect():
    global ser

    if PORT is None:
        return

    try:
        ser = serial.Serial(PORT, BAUDRATE, timeout=0.1)

        stop_event.clear()

        # print("Controller connected")
        # print("Waiting for input...")

        while not stop_event.is_set():
            data = ser.read(1)

            if not data:
                continue

            key = data.decode(errors="ignore")

            if key == "U":
                key_press(U_num)

            elif key == "D":
                key_press(D_num)

            elif key == "L":
                key_press(L_num)

            elif key == "R":
                key_press(R_num)

            elif key == "E":
                key_press(E_num)

    except serial.SerialException:
        pass
        # print("Controller Disconnected")

    finally:
        if ser is not None and ser.is_open:
            ser.close()

        ser = None

        # print("Serial port closed")


def disconnect():

    stop_event.set()

    # print("Controller disconnected")


def button_click():

    global button_text
    global message

    if button_text == "Connect":
        find_port()

        if PORT is None:
            message = "No Controller Found"
            label.config(text=message)
            return

        button_text = "Disconnect"
        message = "Controller Connected"

        button.config(text=button_text)
        label.config(text=message)

        thread = threading.Thread(target=connect, daemon=True)

        thread.start()

    elif button_text == "Disconnect":
        disconnect()

        button_text = "Connect"
        message = "Controller Disconnected"

        button.config(text=button_text)
        label.config(text=message)


# window = tk.Tk()
window = tk.Window(themename="solar")

window.title("Controller")
window.geometry("400x300")
window.resizable(False, False)


icon = tk.PhotoImage(file= "images/icon.png")
window.iconphoto(True, icon)

find_port()

label = tk.Label(window, text=message, font=("Arial", 15))

label.pack(pady=50)

button = tk.Button(window, text=button_text, command=button_click)

button.place(x=150, y=200, width=100, height=40)

window.after(1000, check_controller)

window.mainloop()
