@echo off
echo ===================================================
echo   Laboratory Analyzer - EXE Generator
echo ===================================================
echo.
echo Installing PyInstaller...
pip install pyinstaller pillow customtkinter pandas matplotlib
echo.
echo Building executable...
pyinstaller --noconfirm --onefile --windowed --icon="icon.png" --add-data "g.csv;." --name "Lab_Analyzer" modern_analyzer.py
echo.
echo ===================================================
echo   DONE! Your app is in the 'dist' folder.
echo   You can send 'Lab_Analyzer.exe' to your father.
echo ===================================================
pause
