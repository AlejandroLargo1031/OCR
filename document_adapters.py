"""
Adaptadores específicos para cada tipo de documento.

Este módulo contiene las implementaciones concretas de los adaptadores
para cada tipo de documento soportado.
"""

import re
from typing import Optional
from document_adapter import DocumentAdapter, DocumentData, DocumentType
from ocr_parsers import (
    parse_soat_paddle,
    parse_cedula,
    parse_licencia_transito,
    parse_cedula_chile,
    parse_greencard_usa,
    parse_dni_peru
)


class SOATAdapter(DocumentAdapter):
    """Adaptador para documentos SOAT."""
    
    def parse(self, text: str) -> DocumentData:
        """Parsea un documento SOAT."""
        data = parse_soat_paddle(text)
        
        return DocumentData(
            placa=data.get('placa'),
            aseguradora=data.get('aseguradora'),
            nit=data.get('nit'),
            poliza=data.get('poliza'),
            vigencia_desde=data.get('vigencia_desde'),
            vigencia_hasta=data.get('vigencia_hasta')
        )
    
    def get_document_type(self) -> DocumentType:
        return DocumentType.SOAT
    
    def validate_text(self, text: str) -> bool:
        """Valida si el texto parece ser un SOAT."""
        text_upper = text.upper()
        keywords = ['SOAT', 'SEGURO', 'OBLIGATORIO', 'ACCIDENTES', 'TRANSITO', 'PLACA']
        return sum(1 for keyword in keywords if keyword in text_upper) >= 3


class CedulaAdapter(DocumentAdapter):
    """Adaptador para cédulas colombianas."""
    
    def parse(self, text: str) -> DocumentData:
        """Parsea una cédula colombiana."""
        data = parse_cedula(text)
        
        return DocumentData(
            document_number=data.get('document_number'),
            first_names=data.get('first_names'),
            last_names=data.get('last_names'),
            sex=data.get('sex'),
            nationality=data.get('nationality'),
            birth_date=data.get('birth_date'),
            birth_place=data.get('birth_place'),
            issue_date=data.get('issue_date'),
            expiry_date=data.get('expiry_date')
        )
    
    def get_document_type(self) -> DocumentType:
        return DocumentType.CEDULA
    
    def validate_text(self, text: str) -> bool:
        """Valida si el texto parece ser una cédula colombiana."""
        text_upper = text.upper()
        keywords = ['CEDULA', 'CIUDADANIA', 'REPUBLICA', 'COLOMBIA', 'IDENTIFICACION']
        return sum(1 for keyword in keywords if keyword in text_upper) >= 2


class LicenciaTransitoAdapter(DocumentAdapter):
    """Adaptador para licencias de tránsito colombianas."""
    
    def parse(self, text: str) -> DocumentData:
        """Parsea una licencia de tránsito."""
        data = parse_licencia_transito(text)
        
        return DocumentData(
            document_number=data.get('document_number'),
            first_names=data.get('first_names'),
            last_names=data.get('last_names'),
            licencia_number=data.get('licencia_number'),
            categoria=data.get('categoria'),
            sex=data.get('sex'),
            birth_date=data.get('birth_date'),
            fecha_expedicion=data.get('fecha_expedicion'),
            fecha_vencimiento=data.get('fecha_vencimiento'),
            restricciones=data.get('restricciones')
        )
    
    def get_document_type(self) -> DocumentType:
        return DocumentType.LICENCIA_TRANSITO
    
    def validate_text(self, text: str) -> bool:
        """Valida si el texto parece ser una licencia de tránsito."""
        text_upper = text.upper()
        keywords = ['LICENCIA', 'CONDUCIR', 'TRANSITO', 'CATEGORIA', 'EXPEDICION']
        return sum(1 for keyword in keywords if keyword in text_upper) >= 2


class CedulaChileAdapter(DocumentAdapter):
    """Adaptador para cédulas chilenas."""
    
    def parse(self, text: str) -> DocumentData:
        """Parsea una cédula chilena."""
        data = parse_cedula_chile(text)
        
        # Construir nombres completos para consistencia
        full_last_names = None
        if data.get('last_names'):
            full_last_names = data.get('last_names')
        
        return DocumentData(
            run=data.get('run'),
            document_number=data.get('document_number'),
            first_names=data.get('first_names'),
            last_names=full_last_names,
            first_lastname=data.get('first_lastname'),
            second_lastname=data.get('second_lastname'),
            nationality=data.get('nationality'),
            sex=data.get('sex'),
            birth_date=data.get('birth_date'),
            issue_date=data.get('issue_date'),
            expiry_date=data.get('expiry_date')
        )
    
    def get_document_type(self) -> DocumentType:
        return DocumentType.CEDULA_CHILE
    
    def validate_text(self, text: str) -> bool:
        """Valida si el texto parece ser una cédula chilena."""
        text_upper = text.upper()
        keywords = ['CHILE', 'REPUBLICA', 'CEDULA', 'IDENTIDAD', 'RUN']
        return sum(1 for keyword in keywords if keyword in text_upper) >= 2


class GreenCardAdapter(DocumentAdapter):
    """Adaptador para Green Cards estadounidenses."""
    
    def parse(self, text: str) -> DocumentData:
        """Parsea una Green Card."""
        data = parse_greencard_usa(text)
        
        return DocumentData(
            uscis_number=data.get('uscis_number'),
            surname=data.get('surname'),
            given_name=data.get('given_name'),
            first_names=data.get('given_name'),  # Mapear también a first_names
            last_names=data.get('surname'),      # Mapear también a last_names
            category=data.get('category'),
            country_of_birth=data.get('country_of_birth'),
            birth_place=data.get('country_of_birth'),  # País de nacimiento
            nationality=data.get('country_of_birth'),  # Usar país de nacimiento
            birth_date=data.get('birth_date'),
            sex=data.get('sex'),
            card_expires=data.get('card_expires'),
            expiry_date=data.get('card_expires'),  # Mapear también a expiry_date
            resident_since=data.get('resident_since'),
            issue_date=data.get('resident_since')  # Usar como fecha de emisión aproximada
        )
    
    def get_document_type(self) -> DocumentType:
        return DocumentType.GREENCARD
    
    def validate_text(self, text: str) -> bool:
        """Valida si el texto parece ser una Green Card."""
        text_upper = text.upper()
        keywords = ['UNITED STATES', 'PERMANENT RESIDENT', 'USCIS', 'GREEN CARD', 'ALIEN']
        return sum(1 for keyword in keywords if keyword in text_upper) >= 2


class DNIPeruAdapter(DocumentAdapter):
    """Adaptador para DNIs peruanos."""
    
    def parse(self, text: str) -> DocumentData:
        """Parsea un DNI peruano."""
        data = parse_dni_peru(text)
        
        # Construir nombres completos
        full_last_names = []
        if data.get('first_lastname'):
            full_last_names.append(data.get('first_lastname'))
        if data.get('second_lastname'):
            full_last_names.append(data.get('second_lastname'))
        
        return DocumentData(
            cui=data.get('cui'),
            dni_number=data.get('dni_number'),
            document_number=data.get('dni_number'),  # Mapear también a document_number
            first_lastname=data.get('first_lastname'),
            second_lastname=data.get('second_lastname'),
            last_names=' '.join(full_last_names) if full_last_names else None,
            first_names=data.get('first_names'),
            nationality="PERUANA",  # DNI peruano implica nacionalidad peruana
            sex=data.get('sex'),
            marital_status=data.get('marital_status'),
            birth_date=data.get('birth_date'),
            birth_ubigeo=data.get('birth_ubigeo'),
            birth_place=data.get('birth_ubigeo'),  # Ubigeo como lugar de nacimiento
            issue_date=data.get('issue_date'),
            expiry_date=data.get('expiry_date'),
            voting_group=data.get('voting_group'),
            organ_donation=data.get('organ_donation')
        )
    
    def get_document_type(self) -> DocumentType:
        return DocumentType.DNI_PERU
    
    def validate_text(self, text: str) -> bool:
        """Valida si el texto parece ser un DNI peruano."""
        text_upper = text.upper()
        keywords = ['PERU', 'REPUBLICA', 'DNI', 'DOCUMENTO', 'IDENTIDAD', 'CUI']
        return sum(1 for keyword in keywords if keyword in text_upper) >= 2


def register_all_adapters():
    """Registra todos los adaptadores en el factory."""
    from document_adapter import DocumentAdapterFactory
    
    # Registrar adaptadores
    DocumentAdapterFactory.register_adapter(DocumentType.SOAT, SOATAdapter())
    DocumentAdapterFactory.register_adapter(DocumentType.CEDULA, CedulaAdapter())
    DocumentAdapterFactory.register_adapter(DocumentType.LICENCIA_TRANSITO, LicenciaTransitoAdapter())
    DocumentAdapterFactory.register_adapter(DocumentType.CEDULA_CHILE, CedulaChileAdapter())
    DocumentAdapterFactory.register_adapter(DocumentType.GREENCARD, GreenCardAdapter())
    DocumentAdapterFactory.register_adapter(DocumentType.DNI_PERU, DNIPeruAdapter())
