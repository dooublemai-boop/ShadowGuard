<p align="center">
  <img src="icon.ico" alt="ShadowGuard Pro" width="96" height="96">
</p>

<h1 align="center">ShadowGuard Pro</h1>

<p align="center">
  <strong>Window-level privacy mask for your screen</strong><br>
  Protect sensitive content from shoulder surfers in public spaces.
</p>

<p align="center">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows-blue">
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-green">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-yellow">
</p>

---

## Features

- **Precise Window Binding** — Select any visible window to protect. The mask automatically tracks target position, size, and visibility state.
- **Frosted Glass Effect** — Default blur-style mask via Windows DWM composition.
- **Custom Color Mask** — Pick any color with adjustable opacity (10%–100%).
- **Custom Image Mask** — Use your own image as the overlay background.
- **Secret Unlock Gesture** — Hold `Alt` + double-click the taskbar to temporarily reveal the protected window.
- **Exit Password Lock** — Password verification required to close the app, preventing unauthorized termination.
- **System Tray** — Minimizes to tray and keeps protecting in the background.
- **Auto-start on Boot** — Optional silent launch at Windows startup.
- **9 Languages** — Simplified Chinese, Traditional Chinese, English, Japanese, Korean, Spanish, French, German, Russian.

## Screenshots

> The control panel uses a Catppuccin-inspired dark theme.

<p align="center">
  <img src="check.svg" width="480" alt="UI Preview">
</p>

## Quick Start

### Requirements

- Windows 10 / 11
- Python 3.10+

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run

```bash
python main.py
```

Add `--silent` to start minimized to the system tray:

```bash
python main.py --silent
```

### Build EXE

```bash
pip install pyinstaller
pyinstaller -w -F --name "ShadowGuard" --icon="icon.ico" --add-data "icon.ico;." main.py
```

The output binary will be in `dist/ShadowGuard.exe`.

## Usage

1. **Select Target** — Launch the app, choose the window you want to protect from the dropdown, then click **Bind & Protect**.
2. **Adjust Mask** — Use the visual settings panel to switch between frosted glass, custom color, or custom image. Drag the density slider to control opacity.
3. **Unlock Temporarily** — Hold the `Alt` key and double-click anywhere on the taskbar. The mask fades out. Minimizing and restoring the target window will re-engage the mask.
4. **Exit** — Right-click the tray icon and choose **Exit**. You will be prompted for the admin password (default: `123`).
5. **Change Password** — Open **Settings** to set a new exit password.

## Project Structure

```
ShadowGuard/
├── main.py             # Application source (single-file)
├── icon.ico            # Application icon
├── check.svg           # UI preview asset
├── requirements.txt    # Python dependencies
├── .gitignore
└── README.md
```

## Tech Stack

| Layer       | Technology                          |
|-------------|-------------------------------------|
| GUI         | PySide6 (Qt for Python)             |
| Win32 API   | pywin32 (`win32gui`, `win32con`)    |
| Input Hook  | pynput (keyboard + mouse listeners) |
| DWM Effects | `ctypes` → `dwmapi`, `user32`       |
| Packaging   | PyInstaller                         |

## License

This project is licensed under the MIT License.
