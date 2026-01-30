@echo off
echo ================================================
echo Chaotic System - Compilation and Execution
echo ================================================
echo.

REM Check for g++ compiler
where g++ >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] g++ compiler not found!
    echo.
    echo Please install MinGW-w64 or MSYS2:
    echo - MinGW-w64: https://www.mingw-w64.org/
    echo - MSYS2: https://www.msys2.org/
    echo.
    echo Alternative: Use MSVC (Visual Studio)
    echo   cl /std:c++17 /O2 /EHsc chaotic_system.cpp
    echo.
    pause
    exit /b 1
)

echo [1/3] Compiling chaotic_system.cpp...
g++ -std=c++17 -O3 -Wall -Wextra chaotic_system.cpp -o chaotic_system.exe

if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Compilation failed!
    pause
    exit /b 1
)

echo [SUCCESS] Compilation completed!
echo.

echo [2/3] Running simulation...
echo.
chaotic_system.exe

if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Execution failed!
    pause
    exit /b 1
)

echo.
echo [3/3] Simulation completed!
echo.
echo Output file: chaotic_system_output.csv
echo.

REM Check if Python is available for visualization
where python >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    echo Python detected! You can visualize results with:
    echo   python visualize_chaos.py
    echo.
)

pause
