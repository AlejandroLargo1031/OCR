#!/usr/bin/env python3
"""
Script de prueba para el sistema OCR
"""

from ocr_processor import extract_text_paddle
from ocr_parsers import (
    parse_soat_paddle, 
    parse_cedula, 
    parse_licencia_transito,
    parse_cedula_chile,
    parse_greencard_usa,
    parse_dni_peru
)
import os

def test_ocr(image_path, doc_type=None, country=None):
    """Prueba OCR en una imagen"""
    print(f"\n{'='*60}")
    print(f"Procesando: {os.path.basename(image_path)}")
    if country:
        print(f"País: {country}")
    print(f"{'='*60}")
    
    try:
        # Extraer texto
        print("\nExtrayendo texto...")
        text = extract_text_paddle(image_path)
        
        print("\nTexto extraído:")
        print("-" * 60)
        print(text)
        print("-" * 60)
        
        # Parsear según tipo de documento
        if doc_type == "SOAT":
            print("\nParseando datos del SOAT...")
            data = parse_soat_paddle(text)
            print("\nDatos extraídos:")
            for key, value in data.items():
                print(f"  • {key}: {value}")
                
        elif doc_type == "CEDULA":
            print("\nParseando datos de la Cédula Colombiana...")
            data = parse_cedula(text)
            print("\nDatos extraídos:")
            for key, value in data.items():
                print(f"  • {key}: {value}")
                
        elif doc_type == "LICENCIA_TRANSITO":
            print("\nParseando datos de la Licencia de Tránsito...")
            data = parse_licencia_transito(text)
            print("\nDatos extraídos:")
            for key, value in data.items():
                print(f"  • {key}: {value}")
        
        elif doc_type == "CEDULA_CHILE":
            print("\nParseando datos de la Cédula Chilena...")
            data = parse_cedula_chile(text)
            print("\nDatos extraídos:")
            for key, value in data.items():
                print(f"  • {key}: {value}")
        
        elif doc_type == "GREENCARD":
            print("\nParseando datos de la Green Card (EE.UU.)...")
            data = parse_greencard_usa(text)
            print("\nDatos extraídos:")
            for key, value in data.items():
                print(f"  • {key}: {value}")
        
        elif doc_type == "DNI_PERU":
            print("\nParseando datos del DNI Peruano...")
            data = parse_dni_peru(text)
            print("\nDatos extraídos:")
            for key, value in data.items():
                print(f"  • {key}: {value}")
        
        return True
        
    except Exception as e:
        print(f"\nError: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    # Directorio de muestras
    samples_dir = "/home/alejandro/Escritorio/OCR/samples"
    
    # Lista de archivos de prueba
    # Formato: (nombre_archivo, tipo_documento, país)
    test_files = [
        # Documentos colombianos
        ("soat.jpg", "SOAT", "Colombia"),
        ("cedula.png", "CEDULA", "Colombia"),
        ("targeta.png", "LICENCIA_TRANSITO", "Colombia"),
        # Documentos de otros países
        ("cedula-chile.jpg", "CEDULA_CHILE", "Chile"),
        ("cedula-eeuu.png", "GREENCARD", "EE.UU."),
        ("cedula-peruana.jpg", "DNI_PERU", "Perú"),
    ]
    
    print("\nIniciando pruebas de OCR multi-país...")
    print(f"Directorio de muestras: {samples_dir}")
    
    results = []
    for filename, doc_type, country in test_files:
        filepath = os.path.join(samples_dir, filename)
        
        if os.path.exists(filepath):
            success = test_ocr(filepath, doc_type, country)
            results.append((filename, country, success))
        else:
            print(f"\nArchivo no encontrado: {filename}")
            results.append((filename, country, False))
    
    # Resumen
    print(f"\n{'='*60}")
    print("RESUMEN DE PRUEBAS")
    print(f"{'='*60}")
    for filename, country, success in results:
        status = "EXITO" if success else "FALLÓ"
        print(f"{status}: {filename} ({country})")
    
    print("\n")

