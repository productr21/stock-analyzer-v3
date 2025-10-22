@echo off
REM Installation script for Indian Stock Analyzer (Windows)

echo ==========================================
echo Indian Stock Analyzer - Installation
echo ==========================================
echo.

REM Check Python
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python not found. Please install Python 3.8 or higher.
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

python --version
echo.

REM Create virtual environment
set /p create_venv="Create virtual environment? (recommended) [Y/n]: "
if /i "%create_venv%"=="" set create_venv=Y
if /i "%create_venv%"=="Y" (
    echo Creating virtual environment...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo Virtual environment created and activated
    echo.
)

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install packages
echo Installing Python packages...
echo This may take several minutes...
echo.

pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo WARNING: Some packages failed to install
    echo Trying without TA-Lib...
    
    REM Create temp requirements without ta-lib
    findstr /v "ta-lib" requirements.txt > requirements_temp.txt
    pip install -r requirements_temp.txt
    del requirements_temp.txt
    
    echo.
    echo TA-Lib was skipped. The app will work with limited functionality.
    echo To install TA-Lib on Windows:
    echo 1. Download wheel from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#ta-lib
    echo 2. Install with: pip install TA_Lib-0.4.XX-cpXX-cpXX-win_amd64.whl
) else (
    echo.
    echo All packages installed successfully!
)

echo.

REM Create .env file
if not exist ".env" (
    echo Creating .env file...
    copy .env.example .env
    echo .env file created. You can add API keys later.
    echo.
)

REM Run setup test
echo Running setup test...
python test_setup.py

echo.
echo ==========================================
echo Installation Complete!
echo ==========================================
echo.
echo To start the application:
echo   streamlit run app.py
echo.
echo For command-line analysis:
echo   python run_analysis.py
echo.
echo See QUICKSTART.md for next steps!
echo.
pause
