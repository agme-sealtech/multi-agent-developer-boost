@echo off
echo ========================================
echo Setup - Claude Multi-Agent System
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python no esta instalado
    echo Por favor instala Python 3.8 o superior desde https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Verificando Python...
python --version
echo.

echo [2/4] Instalando dependencias...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Fallo la instalacion de dependencias
    pause
    exit /b 1
)
echo.

echo [3/4] Configurando variables de entorno...
if not exist .env (
    copy .env.example .env
    echo Archivo .env creado. Por favor editalo y agrega tus API keys.
    echo.
    echo Necesitas:
    echo   - ANTHROPIC_API_KEY: https://console.anthropic.com/
    echo   - TRELLO_API_KEY (opcional): https://trello.com/power-ups/admin
    echo.
) else (
    echo Archivo .env ya existe. No se sobrescribe.
    echo.
)

echo [4/4] Verificando estructura...
if exist agents\ (
    echo [OK] Carpeta agents encontrada
) else (
    echo [ERROR] Carpeta agents no encontrada
)

if exist utils\ (
    echo [OK] Carpeta utils encontrada
) else (
    echo [ERROR] Carpeta utils no encontrada
)
echo.

echo ========================================
echo Setup completado!
echo ========================================
echo.
echo Proximos pasos:
echo   1. Edita el archivo .env y agrega tu ANTHROPIC_API_KEY
echo   2. (Opcional) Agrega tus credenciales de Trello
echo   3. Ejecuta: python main.py --help
echo.
echo Ejemplos de uso:
echo   python main.py code-review
echo   python main.py develop "Tu tarea aqui"
echo   python example_usage.py
echo.

pause
