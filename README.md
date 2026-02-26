# WebP → JPEG Converter

A simple Windows desktop app to batch convert WebP images to JPEG.

---

## Requirements

- Windows 10 or later
- Python 3.10+ installed — download from [python.org](https://www.python.org/downloads/)

> ⚠️ During Python installation, make sure to tick **"Add Python to PATH"** before clicking Install.

---

## First-Time Setup & Build

You only need to do this once to generate the `.exe` file.

1. Download and unzip this project folder somewhere on your PC (e.g. `C:\webp-converter`)
2. Open the folder and double-click **`build.bat`**
3. Wait for it to finish — it will automatically:
   - Install required Python packages (`Pillow`, `PyInstaller`)
   - Build the `.exe` file
4. Your ready-to-use app will be at:

```
dist\WebP-to-JPEG-Converter.exe
```

You can move or copy this `.exe` anywhere on your PC — it's fully self-contained.

---

## Using the App

1. Double-click `WebP-to-JPEG-Converter.exe`
2. Click **Browse…** next to *Input folder* and select the folder containing your `.webp` files
3. Click **Browse…** next to *Output folder* and select where you want the `.jpg` files saved
4. Adjust the **JPEG Quality** slider if needed (default is 90, higher = better quality & larger file size)
5. Click **Convert**
6. A summary will appear when done showing how many files were converted

---

## Troubleshooting

**`python` is not recognized**
→ Python is not in your PATH. Re-run the Python installer and tick "Add Python to PATH", then restart your terminal.

**`WinError 2` during pip install**
→ This is a harmless Windows file-locking warning. The build will continue normally.

**Build fails with other errors**
→ Try running `build.bat` as Administrator (right-click → Run as administrator).
