#!/bin/bash

# Script de instalación del sistema OCR
# Uso: ./install.sh

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                                                              ║"
echo "║        INSTALACIÓN DEL SISTEMA OCR MULTI-PAÍS                ║"
echo "║                                                              ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# Verificar Python
echo "1 Verificando Python..."
if ! command -v python3 &> /dev/null; then
    echo "Python 3 no está instalado"
    exit 1
fi
echo "Python $(python3 --version) detectado"
echo ""

# Crear entorno virtual si no existe
if [ ! -d "venv" ]; then
    echo "2  Creando entorno virtual..."
    python3 -m venv venv
    echo " Entorno virtual creado"
else
    echo "2  Entorno virtual ya existe"
fi
echo ""

# Activar entorno virtual
echo "3  Activando entorno virtual..."
source venv/bin/activate
echo " Entorno virtual activado"
echo ""

# Actualizar pip
echo "4  Actualizando pip..."
pip install --upgrade pip > /dev/null 2>&1
echo " pip actualizado"
echo ""

# Instalar dependencias
echo "5  Instalando dependencias..."
echo "    (Esto puede tomar varios minutos...)"
pip install -r requirements.txt
echo " Dependencias instaladas"
echo ""

# Verificar instalación
echo "6  Verificando instalación..."
python -c "from paddleocr import PaddleOCR; print(' PaddleOCR OK')"
python -c "from fastapi import FastAPI; print(' FastAPI OK')"
echo ""

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                                                              ║"
echo "║        INSTALACIÓN COMPLETADA                                ║"
echo "║                                                              ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""
echo "   Próximos pasos:"
echo ""
echo "   Para ejecutar pruebas:"
echo "   ./run_tests.sh"
echo ""
echo "   Para iniciar el servidor:"
echo "   ./start_server.sh"
echo ""
echo "   O manualmente:"
echo "   source venv/bin/activate"
echo "   python test_ocr.py"
echo ""

