from fastapi import FastAPI, UploadFile, File, Form
from ocr_processor import extract_text_paddle
from document_adapter import DocumentProcessor, DocumentType
from document_adapters import register_all_adapters
import tempfile
import os

# Registrar todos los adaptadores al iniciar la aplicación
register_all_adapters()

app = FastAPI(
    title="OCR Documents API - Patrón Adapter",
    description="API para extraer información de documentos de múltiples países usando OCR con patrón Adapter",
    version="3.0.0"
)

# Crear procesador de documentos
document_processor = DocumentProcessor()

@app.get("/")
async def root():
    """Endpoint raíz con información de la API"""
    supported_types = document_processor.factory.get_supported_types()
    
    return {
        "message": "OCR Documents API - Patrón Adapter",
        "version": "3.0.0",
        "pattern": "Adapter Pattern",
        "supported_documents": {
            "colombia": ["SOAT", "CEDULA", "LICENCIA_TRANSITO"],
            "chile": ["CEDULA_CHILE"],
            "usa": ["GREENCARD"],
            "peru": ["DNI_PERU"]
        },
        "supported_types": [doc_type.value for doc_type in supported_types],
        "endpoint": "/api/v1/ocr/extract",
        "auto_detection": "Sí - omitir doc_type para auto-detección"
    }

@app.post("/api/v1/ocr/extract")
async def extract_document_data(
    file: UploadFile = File(..., description="Imagen del documento a procesar"),
    doc_type: str = Form(None, description="Tipo de documento (opcional): SOAT, CEDULA, LICENCIA_TRANSITO, CEDULA_CHILE, GREENCARD, DNI_PERU. Si se omite, se auto-detecta.")
):
    """
    Extrae información de documentos de múltiples países usando OCR con patrón Adapter.
    
    **Nuevas características con patrón Adapter:**
    - Auto-detección de tipo de documento (omitir doc_type)
    - Estructura de datos unificada
    - Fácil extensión para nuevos países/documentos
    - Validación automática de documentos
    
    Tipos de documento soportados:
    
    **Colombia:**
    - SOAT: Seguro Obligatorio de Accidentes de Tránsito
    - CEDULA: Cédula de Ciudadanía
    - LICENCIA_TRANSITO: Licencia de Tránsito (Tarjeta de Propiedad)
    
    **Chile:**
    - CEDULA_CHILE: Cédula de Identidad Chilena
    
    **EE.UU.:**
    - GREENCARD: Permanent Resident Card (Green Card)
    
    **Perú:**
    - DNI_PERU: Documento Nacional de Identidad Peruano
    
    **Auto-detección:**
    - Si no especificas doc_type, el sistema detectará automáticamente el tipo de documento
    - Útil cuando no estás seguro del tipo de documento
    
    Returns:
        JSON con los datos extraídos del documento usando estructura unificada
    """
    temp_path = None
    try:
        # Guardar archivo temporal
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp:
            temp.write(await file.read())
            temp_path = temp.name

        # Extraer texto con PaddleOCR
        text = extract_text_paddle(temp_path)
        
        # Determinar tipo de documento
        document_type = None
        if doc_type:
            try:
                document_type = DocumentType(doc_type.upper())
            except ValueError:
                supported_types = [dt.value for dt in document_processor.factory.get_supported_types()]
                return {
                    "success": False, 
                    "error": f"Tipo de documento no válido: {doc_type}",
                    "supported_types": supported_types,
                    "msg": "Usa uno de los tipos soportados o omite el parámetro para auto-detección"
                }
        
        # Procesar documento usando el patrón Adapter
        result = document_processor.process_document(text, document_type)
        
        # Agregar información adicional
        if result["success"]:
            # Filtrar campos null para respuesta más limpia
            if "data" in result and result["data"]:
                result["data"] = {k: v for k, v in result["data"].items() if v is not None}
            
            result["pattern"] = "Adapter Pattern"
            result["auto_detected"] = document_type is None
            result["msg"] = "Documento procesado exitosamente usando patrón Adapter"
        
        return result

    except Exception as e:
        return {
            "success": False, 
            "error": f"Error al procesar el documento: {str(e)}",
            "pattern": "Adapter Pattern"
        }
    
    finally:
        # Asegurar que el archivo temporal se elimine siempre
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

@app.get("/api/v1/ocr/supported-types")
async def get_supported_types():
    """
    Retorna los tipos de documentos soportados y sus adaptadores.
    
    Returns:
        Lista de tipos de documentos soportados con información de sus adaptadores
    """
    supported_types = document_processor.factory.get_supported_types()
    
    types_info = []
    for doc_type in supported_types:
        adapter = document_processor.factory.get_adapter(doc_type)
        types_info.append({
            "type": doc_type.value,
            "adapter_class": adapter.__class__.__name__,
            "description": f"Adaptador para {doc_type.value}"
        })
    
    return {
        "success": True,
        "supported_types": types_info,
        "total_count": len(supported_types),
        "pattern": "Adapter Pattern"
    }

@app.post("/api/v1/ocr/auto-detect")
async def auto_detect_document(
    file: UploadFile = File(..., description="Imagen del documento para auto-detección")
):
    """
    Auto-detecta el tipo de documento sin procesar los datos.
    
    Útil para determinar qué tipo de documento es antes de procesarlo.
    
    Returns:
        Tipo de documento detectado o error si no se puede detectar
    """
    temp_path = None
    try:
        # Guardar archivo temporal
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp:
            temp.write(await file.read())
            temp_path = temp.name

        # Extraer texto con PaddleOCR
        text = extract_text_paddle(temp_path)
        
        # Auto-detectar tipo de documento
        detected_type = document_processor.factory.auto_detect_document_type(text)
        
        if detected_type:
            return {
                "success": True,
                "detected_type": detected_type.value,
                "confidence": "high",  # Podrías implementar un sistema de confianza
                "msg": f"Documento detectado como: {detected_type.value}"
            }
        else:
            supported_types = [dt.value for dt in document_processor.factory.get_supported_types()]
            return {
                "success": False,
                "error": "No se pudo detectar el tipo de documento",
                "supported_types": supported_types,
                "msg": "El documento no coincide con ningún tipo conocido"
            }

    except Exception as e:
        return {
            "success": False, 
            "error": f"Error al detectar el documento: {str(e)}"
        }
    
    finally:
        # Asegurar que el archivo temporal se elimine siempre
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
