#!/bin/bash

echo "========================================"
echo "Setup - Claude Multi-Agent System"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 no está instalado"
    echo "Por favor instala Python 3.8 o superior"
    exit 1
fi

echo "[1/4] Verificando Python..."
python3 --version
echo ""

echo "[2/4] Instalando dependencias..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Fallo la instalación de dependencias"
    exit 1
fi
echo ""

echo "[3/4] Configurando variables de entorno..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "Archivo .env creado. Por favor edítalo y agrega tus API keys."
    echo ""
    echo "Necesitas:"
    echo "  - ANTHROPIC_API_KEY: https://console.anthropic.com/"
    echo "  - TRELLO_API_KEY (opcional): https://trello.com/power-ups/admin"
    echo ""
else
    echo "Archivo .env ya existe. No se sobrescribe."
    echo ""
fi

echo "[4/4] Verificando estructura..."
if [ -d "agents" ]; then
    echo "[OK] Carpeta agents encontrada"
else
    echo "[ERROR] Carpeta agents no encontrada"
fi

if [ -d "utils" ]; then
    echo "[OK] Carpeta utils encontrada"
else
    echo "[ERROR] Carpeta utils no encontrada"
fi
echo ""

# Make scripts executable
chmod +x main.py
chmod +x example_usage.py

echo "========================================"
echo "Setup completado!"
echo "========================================"
echo ""
echo "Próximos pasos:"
echo "  1. Edita el archivo .env y agrega tu ANTHROPIC_API_KEY"
echo "  2. (Opcional) Agrega tus credenciales de Trello"
echo "  3. Ejecuta: python3 main.py --help"
echo ""
echo "Ejemplos de uso:"
echo "  python3 main.py code-review"
echo "  python3 main.py develop \"Tu tarea aquí\""
echo "  python3 example_usage.py"
echo ""
