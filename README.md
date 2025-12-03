# Camera Color Picker (Desktop)

A simple desktop app that lets you point your webcam at anything, click on the live video, and grab the exact HEX/RGB color of that pixel. You can copy the HEX code to your clipboard or build a small palette of saved colors.

Built with:

- Python
- OpenCV (webcam capture)
- Tkinter (GUI)
- Pillow (image handling)

---

## Features

- Live webcam preview
- Click anywhere on the video to pick a color
- Green crosshair shows exactly where you clicked
- Display of:
  - HEX color (e.g. `#3FA7D6`)
  - RGB values (e.g. `63, 167, 214`)
- One-click **Copy HEX**
- Save colors into a list for later reference
- Double-click any saved color to copy its HEX code again

---

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/camera-color-picker-desktop.git
cd camera-color-picker-desktop
