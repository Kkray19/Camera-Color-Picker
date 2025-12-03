import cv2
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk


class ColorPickerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Camera Color Picker")

        self.cap = cv2.VideoCapture(0)
        self.frame_width = 640
        self.frame_height = 480
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.frame_width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.frame_height)

        self.current_frame = None
        self.current_color = None
        self.crosshair_pos = None

        main_frame = ttk.Frame(root, padding=10)
        main_frame.grid(row=0, column=0, sticky="nsew")
        root.rowconfigure(0, weight=1)
        root.columnconfigure(0, weight=1)

        self.video_label = tk.Label(main_frame)
        self.video_label.grid(row=0, column=0, columnspan=3)
        self.video_label.bind("<Button-1>", self.on_click)

        instruction = ttk.Label(main_frame, text="Click on the video to pick a color")
        instruction.grid(row=1, column=0, columnspan=3, pady=(5, 5))

        self.swatch = tk.Label(main_frame, width=20, height=2, relief="sunken")
        self.swatch.grid(row=2, column=0, pady=(10, 0), sticky="w")

        self.hex_var = tk.StringVar(value="HEX: -")
        self.rgb_var = tk.StringVar(value="RGB: -")
        hex_label = ttk.Label(main_frame, textvariable=self.hex_var)
        rgb_label = ttk.Label(main_frame, textvariable=self.rgb_var)
        hex_label.grid(row=2, column=1, padx=10, sticky="w")
        rgb_label.grid(row=2, column=2, padx=10, sticky="w")

        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=3, column=0, columnspan=3, pady=(10, 0), sticky="w")
        copy_button = ttk.Button(buttons_frame, text="Copy HEX", command=self.copy_hex)
        save_button = ttk.Button(buttons_frame, text="Save Color", command=self.save_color)
        copy_button.grid(row=0, column=0, padx=(0, 10))
        save_button.grid(row=0, column=1)

        saved_frame = ttk.LabelFrame(main_frame, text="Saved Colors", padding=5)
        saved_frame.grid(row=4, column=0, columnspan=3, pady=(10, 0), sticky="nsew")
        main_frame.rowconfigure(4, weight=1)
        main_frame.columnconfigure(0, weight=1)

        self.saved_list = tk.Listbox(saved_frame, height=6)
        self.saved_list.pack(fill="both", expand=True)
        self.saved_list.bind("<Double-Button-1>", self.on_saved_double_click)

        self.update_frame()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def update_frame(self):
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.flip(frame, 1)
            if self.crosshair_pos is not None:
                x, y = self.crosshair_pos
                cv2.line(frame, (x - 10, y), (x + 10, y), (0, 255, 0), 2)
                cv2.line(frame, (x, y - 10), (x, y + 10), (0, 255, 0), 2)
            self.current_frame = frame
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(rgb)
            img = img.resize((self.frame_width, self.frame_height))
            imgtk = ImageTk.PhotoImage(image=img)
            self.video_label.imgtk = imgtk
            self.video_label.configure(image=imgtk)
        self.root.after(15, self.update_frame)

    def on_click(self, event):
        if self.current_frame is None:
            return
        label_width = self.video_label.winfo_width()
        label_height = self.video_label.winfo_height()
        if label_width <= 1 or label_height <= 1:
            return
        x_ratio = event.x / label_width
        y_ratio = event.y / label_height
        h, w, _ = self.current_frame.shape
        x = int(x_ratio * w)
        y = int(y_ratio * h)
        x = max(0, min(w - 1, x))
        y = max(0, min(h - 1, y))
        self.crosshair_pos = (x, y)
        b, g, r = self.current_frame[y, x]
        hex_code = "#{:02X}{:02X}{:02X}".format(r, g, b)
        self.current_color = (r, g, b, hex_code)
        self.swatch.configure(bg=hex_code)
        self.hex_var.set(f"HEX: {hex_code}")
        self.rgb_var.set(f"RGB: {r}, {g}, {b}")

    def copy_hex(self):
        if self.current_color is None:
            return
        hex_code = self.current_color[3]
        self.root.clipboard_clear()
        self.root.clipboard_append(hex_code)
        self.root.update()

    def save_color(self):
        if self.current_color is None:
            return
        r, g, b, hex_code = self.current_color
        self.saved_list.insert(tk.END, f"{hex_code} | RGB({r}, {g}, {b})")

    def on_saved_double_click(self, event):
        selection = self.saved_list.curselection()
        if not selection:
            return
        text = self.saved_list.get(selection[0])
        hex_code = text.split("|")[0].strip()
        self.root.clipboard_clear()
        self.root.clipboard_append(hex_code)
        self.root.update()

    def on_close(self):
        if self.cap.isOpened():
            self.cap.release()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = ColorPickerApp(root)
    root.mainloop()
