@echo off
echo ================================
echo  WebP to JPEG Converter Builder
echo ================================
echo.

echo [1/2] Installing dependencies...
pip install pillow pyinstaller --user --no-warn-script-location

echo.
echo [2/2] Building .exe...
python -m PyInstaller --onefile --windowed ^
  --name "WebP-to-JPEG-Converter" ^
  --icon "src/icon.ico" ^
  --add-data "src/icon.ico;." ^
  src/app.py

if %errorlevel% neq 0 (
    echo ERROR: Build failed. See output above.
    pause
    exit /b 1
)

echo.
echo ================================
echo  Done! Find your .exe at:
echo  dist\WebP-to-JPEG-Converter.exe
echo ================================
pause
