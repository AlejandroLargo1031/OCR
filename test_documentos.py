#!/usr/bin/env python3
"""
Script simple para probar cada tipo de documento del sistema OCR.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from document_adapter import DocumentProcessor, DocumentType
from document_adapters import register_all_adapters
from ocr_processor import extract_text_paddle


def probar_documento(archivo, tipo_documento, nombre_documento):
    """Prueba un documento específico."""
    print("=" * 70)
    print(f"Probando: {nombre_documento}")
    print("=" * 70)
    print(f"Archivo: {archivo}")
    print(f"Tipo: {tipo_documento.value if isinstance(tipo_documento, DocumentType) else tipo_documento}")
    print()
    
    if not os.path.exists(archivo):
        print(f" ERROR: Archivo no encontrado: {archivo}")
        print()
        return False
    
    try:
        # Extraer texto con OCR
        print(" Extrayendo texto con PaddleOCR...")
        text = extract_text_paddle(archivo)
        
        # Procesar documento
        print(" Procesando documento...")
        processor = DocumentProcessor()
        result = processor.process_document(text, tipo_documento if isinstance(tipo_documento, DocumentType) else None)
        
        if result["success"]:
            print(" Documento procesado exitosamente\n")
            
            # Mostrar tipo detectado
            print(f" Tipo detectado: {result['document_type']}")
            if result.get('auto_detected'):
                print(" Auto-detectado: Sí")
            print()
            
            # Mostrar datos extraídos
            print(" Datos extraídos:")
            print("-" * 70)
            data = result["data"]
            
            # Contar campos no nulos
            campos_con_datos = {k: v for k, v in data.items() if v is not None}
            
            if campos_con_datos:
                for key, value in campos_con_datos.items():
                    print(f"  {key:25s}: {value}")
            else:
                print("  (No se extrajeron datos)")
            
            print("-" * 70)
            print(f"\n✓ Total de campos extraídos: {len(campos_con_datos)}")
            print()
            return True
        else:
            print(f" ERROR: {result.get('error', 'Error desconocido')}")
            print()
            return False
            
    except Exception as e:
        print(f" EXCEPCIÓN: {str(e)}")
        import traceback
        traceback.print_exc()
        print()
        return False


def main():
    """Función principal."""
    print("\n" + "=" * 70)
    print("  SISTEMA DE PRUEBAS OCR - DOCUMENTOS DE IDENTIDAD")
    print("=" * 70)
    print()
    
    # Registrar todos los adaptadores
    register_all_adapters()
    
    # Definir documentos disponibles
    documentos = {
        "1": {
            "archivo": "samples/cedula.png",
            "tipo": DocumentType.CEDULA,
            "nombre": "Cédula Colombiana"
        },
        "2": {
            "archivo": "samples/cedula-chile.jpg",
            "tipo": DocumentType.CEDULA_CHILE,
            "nombre": "Cédula Chilena"
        },
        "3": {
            "archivo": "samples/cedula-eeuu.png",
            "tipo": DocumentType.GREENCARD,
            "nombre": "Green Card (EE.UU.)"
        },
        "4": {
            "archivo": "samples/cedula-peruana.jpg",
            "tipo": DocumentType.DNI_PERU,
            "nombre": "DNI Peruano"
        },
        "5": {
            "archivo": "samples/soat.jpg",
            "tipo": DocumentType.SOAT,
            "nombre": "SOAT (Colombia)"
        },
        "6": {
            "archivo": "samples/targeta.png",
            "tipo": DocumentType.LICENCIA_TRANSITO,
            "nombre": "Tarjeta de Propiedad/Licencia de Tránsito (Colombia)"
        }
    }
    
    # Verificar si se pasó un argumento
    if len(sys.argv) > 1:
        opcion = sys.argv[1]
        
        if opcion == "todos":
            # Probar todos los documentos
            print(" Probando TODOS los documentos...\n")
            resultados = []
            for num, doc in documentos.items():
                exito = probar_documento(doc["archivo"], doc["tipo"], doc["nombre"])
                resultados.append((doc["nombre"], exito))
                print()
            
            # Resumen
            print("=" * 70)
            print("  RESUMEN DE PRUEBAS")
            print("=" * 70)
            exitosos = sum(1 for _, exito in resultados if exito)
            fallidos = len(resultados) - exitosos
            print(f"\nTotal de documentos: {len(resultados)}")
            print(f" Exitosos: {exitosos}")
            print(f" Fallidos: {fallidos}")
            print()
            for nombre, exito in resultados:
                simbolo = "✓" if exito else "✗"
                print(f"  {simbolo} {nombre}")
            print()
        elif opcion in documentos:
            # Probar documento específico
            doc = documentos[opcion]
            probar_documento(doc["archivo"], doc["tipo"], doc["nombre"])
        else:
            print(f" Opción inválida: {opcion}\n")
            print("Usa: python test_documentos.py [opción]")
            print("Opciones: 1-6 para documento específico, 'todos' para todos")
            sys.exit(1)
    else:
        # Mostrar menú
        print("Selecciona el documento a probar:\n")
        for num, doc in sorted(documentos.items()):
            print(f"  {num}. {doc['nombre']}")
        print()
        print("  todos. Probar TODOS los documentos")
        print()
        
        opcion = input("Ingresa el número (1-6) o 'todos': ").strip()
        print()
        
        if opcion == "todos":
            # Probar todos
            print(" Probando TODOS los documentos...\n")
            resultados = []
            for num, doc in documentos.items():
                exito = probar_documento(doc["archivo"], doc["tipo"], doc["nombre"])
                resultados.append((doc["nombre"], exito))
                print()
            
            # Resumen
            print("=" * 70)
            print("  RESUMEN DE PRUEBAS")
            print("=" * 70)
            exitosos = sum(1 for _, exito in resultados if exito)
            fallidos = len(resultados) - exitosos
            print(f"\nTotal de documentos: {len(resultados)}")
            print(f" Exitosos: {exitosos}")
            print(f" Fallidos: {fallidos}")
            print()
            for nombre, exito in resultados:
                simbolo = "✓" if exito else "✗"
                print(f"  {simbolo} {nombre}")
            print()
        elif opcion in documentos:
            # Probar documento específico
            doc = documentos[opcion]
            probar_documento(doc["archivo"], doc["tipo"], doc["nombre"])
        else:
            print(f" Opción inválida: {opcion}")
            sys.exit(1)


if __name__ == "__main__":
    main()

