"""
Patrón Adapter para el sistema OCR de documentos de identidad.

Este módulo implementa el patrón Adapter para hacer el sistema más escalable
y mantenible, permitiendo agregar nuevos tipos de documentos fácilmente.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum


class DocumentType(Enum):
    """Tipos de documentos soportados."""
    SOAT = "SOAT"
    CEDULA = "CEDULA"
    LICENCIA_TRANSITO = "LICENCIA_TRANSITO"
    CEDULA_CHILE = "CEDULA_CHILE"
    GREENCARD = "GREENCARD"
    DNI_PERU = "DNI_PERU"


@dataclass
class DocumentData:
    """Estructura común para datos extraídos de documentos."""
    # Datos personales básicos
    document_number: Optional[str] = None
    first_names: Optional[str] = None
    last_names: Optional[str] = None
    full_name: Optional[str] = None
    
    # Datos de identificación
    run: Optional[str] = None
    cui: Optional[str] = None
    dni_number: Optional[str] = None
    uscis_number: Optional[str] = None
    
    # Datos personales
    sex: Optional[str] = None
    nationality: Optional[str] = None
    birth_date: Optional[str] = None
    birth_place: Optional[str] = None
    birth_ubigeo: Optional[str] = None
    
    # Datos del documento
    issue_date: Optional[str] = None
    expiry_date: Optional[str] = None
    
    # Datos específicos por país
    # Chile
    first_lastname: Optional[str] = None
    second_lastname: Optional[str] = None
    
    # USA
    surname: Optional[str] = None
    given_name: Optional[str] = None
    category: Optional[str] = None
    country_of_birth: Optional[str] = None
    card_expires: Optional[str] = None
    resident_since: Optional[str] = None
    
    # Perú
    marital_status: Optional[str] = None
    voting_group: Optional[str] = None
    organ_donation: Optional[str] = None
    
    # SOAT
    placa: Optional[str] = None
    aseguradora: Optional[str] = None
    nit: Optional[str] = None
    poliza: Optional[str] = None
    vigencia_desde: Optional[str] = None
    vigencia_hasta: Optional[str] = None
    
    # Licencia de tránsito
    licencia_number: Optional[str] = None
    categoria: Optional[str] = None
    fecha_expedicion: Optional[str] = None
    fecha_vencimiento: Optional[str] = None
    restricciones: Optional[str] = None


class DocumentAdapter(ABC):
    """Interfaz abstracta para adaptadores de documentos."""
    
    @abstractmethod
    def parse(self, text: str) -> DocumentData:
        """
        Parsea el texto OCR y retorna los datos estructurados.
        
        Args:
            text: Texto extraído por OCR
            
        Returns:
            DocumentData: Datos estructurados del documento
        """
        pass
    
    @abstractmethod
    def get_document_type(self) -> DocumentType:
        """
        Retorna el tipo de documento que maneja este adapter.
        
        Returns:
            DocumentType: Tipo de documento
        """
        pass
    
    @abstractmethod
    def validate_text(self, text: str) -> bool:
        """
        Valida si el texto parece ser del tipo de documento correcto.
        
        Args:
            text: Texto a validar
            
        Returns:
            bool: True si el texto parece válido para este tipo de documento
        """
        pass


class DocumentAdapterFactory:
    """Factory para crear adaptadores de documentos."""
    
    _adapters: Dict[DocumentType, DocumentAdapter] = {}
    
    @classmethod
    def register_adapter(cls, document_type: DocumentType, adapter: DocumentAdapter):
        """Registra un nuevo adaptador."""
        cls._adapters[document_type] = adapter
    
    @classmethod
    def get_adapter(cls, document_type: DocumentType) -> Optional[DocumentAdapter]:
        """Obtiene un adaptador para el tipo de documento especificado."""
        return cls._adapters.get(document_type)
    
    @classmethod
    def get_supported_types(cls) -> list[DocumentType]:
        """Retorna la lista de tipos de documentos soportados."""
        return list(cls._adapters.keys())
    
    @classmethod
    def auto_detect_document_type(cls, text: str) -> Optional[DocumentType]:
        """
        Detecta automáticamente el tipo de documento basado en el texto.
        
        Args:
            text: Texto extraído por OCR
            
        Returns:
            DocumentType: Tipo de documento detectado, o None si no se puede detectar
        """
        for doc_type, adapter in cls._adapters.items():
            if adapter.validate_text(text):
                return doc_type
        return None


class DocumentProcessor:
    """Procesador principal que usa el patrón Adapter."""
    
    def __init__(self):
        self.factory = DocumentAdapterFactory()
    
    def process_document(self, text: str, document_type: Optional[DocumentType] = None) -> Dict[str, Any]:
        """
        Procesa un documento usando el patrón Adapter.
        
        Args:
            text: Texto extraído por OCR
            document_type: Tipo de documento (opcional, se auto-detecta si no se especifica)
            
        Returns:
            Dict: Resultado del procesamiento con datos estructurados
        """
        try:
            # Auto-detectar tipo de documento si no se especifica
            if document_type is None:
                document_type = self.factory.auto_detect_document_type(text)
                if document_type is None:
                    return {
                        "success": False,
                        "error": "No se pudo detectar el tipo de documento",
                        "supported_types": [dt.value for dt in self.factory.get_supported_types()]
                    }
            
            # Obtener adaptador
            adapter = self.factory.get_adapter(document_type)
            if adapter is None:
                return {
                    "success": False,
                    "error": f"No hay adaptador disponible para {document_type.value}",
                    "supported_types": [dt.value for dt in self.factory.get_supported_types()]
                }
            
            # Procesar documento
            document_data = adapter.parse(text)
            
            return {
                "success": True,
                "document_type": document_type.value,
                "data": document_data.__dict__,
                "msg": "Documento procesado exitosamente"
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Error procesando documento: {str(e)}",
                "document_type": document_type.value if document_type else None
            }
