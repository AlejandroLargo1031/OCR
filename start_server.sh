#!/bin/bash

# Script para iniciar el servidor OCR
# Uso: ./start_server.sh

echo " servidor OCR API..."
echo ""

# Activar entorno virtual
source venv/bin/activate

# Iniciar servidor
echo "Servidor corriendo en http://localhost:8000"
echo "Documentación en http://localhost:8000/docs"
echo ""
echo "Presiona Ctrl+C para detener"
echo ""

uvicorn main:app --host 0.0.0.0 --port 8000 --reload

