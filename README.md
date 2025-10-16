# OCR Documents API Multi-País

Sistema OCR para extraer información de documentos de identidad y vehículos de múltiples países usando PaddleOCR y patrón de diseño Adapter.

## Documentos Soportados

| País | Documento | Tipo | Archivo de Prueba |
|------|-----------|------|-------------------|
|  Colombia | Cédula de Ciudadanía | `CEDULA` | `cedula.png` |
|  Colombia | SOAT | `SOAT` | `soat.jpg` |
|  Colombia | Tarjeta de Propiedad | `LICENCIA_TRANSITO` | `targeta.png` |
|  Chile | Cédula de Identidad | `CEDULA_CHILE` | `cedula-chile.jpg` |
|  EE.UU. | Green Card | `GREENCARD` | `cedula-eeuu.png` |
|  Perú | DNI | `DNI_PERU` | `cedula-peruana.jpg` |

## Instalación

### Requisitos Previos
- Python 3.8+
- pip

### Opción 1: Instalación Automática (Recomendado)

```bash
./install.sh
```

### Opción 2: Instalación Manual

```bash
# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

## Uso

### Pruebas Locales (Sin Servidor)

#### Opción A: Script Interactivo (Recomendado)
```bash
source venv/bin/activate
python test_documentos.py
```
Se mostrará un menú para seleccionar el documento a probar.

#### Opción B: Línea de Comandos
```bash
source venv/bin/activate

# Probar documentos específicos
python test_documentos.py 1    # Cédula Colombiana
python test_documentos.py 2    # Cédula Chilena
python test_documentos.py 3    # Green Card (EE.UU.)
python test_documentos.py 4    # DNI Peruano
python test_documentos.py 5    # SOAT
python test_documentos.py 6    # Tarjeta de Propiedad

# Probar TODOS los documentos
python test_documentos.py todos
```

#### Opción C: Script Original
```bash
python test_ocr.py
```

### Servidor API

#### Iniciar el Servidor

```bash
# Opción 1: Script automatizado
./start_server.sh

# Opción 2: Manual
source venv/bin/activate
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

#### Acceder a la Documentación

- **API**: http://localhost:8000
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

#### Ejemplos de Uso con cURL

**Auto-detección de tipo de documento:**
```bash
curl -X POST "http://localhost:8000/api/v1/ocr/extract" \
  -F "file=@samples/cedula.png"
```

**Especificando el tipo de documento:**
```bash
# Cédula Colombiana
curl -X POST "http://localhost:8000/api/v1/ocr/extract" \
  -F "file=@samples/cedula.png" \
  -F "doc_type=CEDULA"

# Cédula Chilena
curl -X POST "http://localhost:8000/api/v1/ocr/extract" \
  -F "file=@samples/cedula-chile.jpg" \
  -F "doc_type=CEDULA_CHILE"

# Green Card
curl -X POST "http://localhost:8000/api/v1/ocr/extract" \
  -F "file=@samples/cedula-eeuu.png" \
  -F "doc_type=GREENCARD"

# DNI Peruano
curl -X POST "http://localhost:8000/api/v1/ocr/extract" \
  -F "file=@samples/cedula-peruana.jpg" \
  -F "doc_type=DNI_PERU"

# SOAT
curl -X POST "http://localhost:8000/api/v1/ocr/extract" \
  -F "file=@samples/soat.jpg" \
  -F "doc_type=SOAT"

# Tarjeta de Propiedad
curl -X POST "http://localhost:8000/api/v1/ocr/extract" \
  -F "file=@samples/targeta.png" \
  -F "doc_type=LICENCIA_TRANSITO"
```

## Datos Extraídos por Documento

### Cédula Colombiana
- Número de documento, nombres, apellidos
- Sexo, nacionalidad
- Fecha de nacimiento, lugar de nacimiento
- Fecha de expedición, fecha de vencimiento

### Cédula Chilena
- RUN, número de documento
- Nombres, primer y segundo apellido
- Sexo, nacionalidad
- Fecha de nacimiento, expedición, vencimiento

### Green Card (EE.UU.)
- USCIS Number
- Apellido, nombre
- Categoría, país de nacimiento
- Fecha de nacimiento, sexo
- Fecha de expiración, residente desde

### DNI Peruano
- DNI, CUI
- Nombres, apellidos
- Sexo, estado civil
- Fecha de nacimiento, ubigeo
- Fecha de expedición, vencimiento
- Grupo de votación, donación de órganos

### SOAT (Colombia)
- Placa del vehículo
- Aseguradora, NIT
- Número de póliza
- Vigencia desde, vigencia hasta

### Tarjeta de Propiedad (Colombia)
- Número de documento, nombres, apellidos
- Número de licencia, categoría
- Sexo, fecha de nacimiento
- Fecha de expedición, vencimiento
- Restricciones

## Arquitectura: Patrón Adapter

El sistema utiliza el **patrón Adapter** para hacer el código escalable y mantenible.

### Ventajas
- **Escalabilidad**: Fácil agregar nuevos países
- **Estructura unificada**: Todos los documentos usan la misma estructura de datos
- **Auto-detección**: El sistema detecta automáticamente el tipo de documento
- **Mantenibilidad**: Código limpio y organizado
- **Validación automática**: Cada adaptador valida su tipo de documento

### Componentes Principales

```
DocumentAdapter (interfaz)
    ├── SOATAdapter
    ├── CedulaAdapter
    ├── LicenciaTransitoAdapter
    ├── CedulaChileAdapter
    ├── GreenCardAdapter
    └── DNIPeruAdapter

DocumentAdapterFactory
    └── Gestiona todos los adaptadores

DocumentProcessor
    └── Procesa documentos usando adaptadores
```

### Ejemplo de Respuesta

```json
{
  "success": true,
  "document_type": "CEDULA_CHILE",
  "pattern": "Adapter Pattern",
  "auto_detected": false,
  "data": {
    "run": "12.749.625-K",
    "document_number": "100000001",
    "first_names": "MARCELA CAROLINA",
    "last_names": "FREDEZ VIDAL",
    "nationality": "CHILENA",
    "sex": "F",
    "birth_date": "21 FEB 1982",
    "issue_date": "1 SEP 2013",
    "expiry_date": "10 AGO 2023"
  },
  "msg": "Documento procesado exitosamente usando patrón Adapter"
}
```

## Cómo Agregar un Nuevo País

### Paso 1: Agregar el Tipo al Enum
Edita `document_adapter.py`:
```python
class DocumentType(Enum):
    # ... tipos existentes ...
    CEDULA_ARGENTINA = "CEDULA_ARGENTINA"
```

### Paso 2: Crear el Parser
Edita `ocr_parsers.py` y agrega:
```python
def parse_cedula_argentina(text: str) -> Dict[str, Any]:
    # Implementar lógica de parsing
    return {...}
```

### Paso 3: Crear el Adaptador
Edita `document_adapters.py`:
```python
class CedulaArgentinaAdapter(DocumentAdapter):
    def parse(self, text: str) -> DocumentData:
        data = parse_cedula_argentina(text)
        return DocumentData(
            document_number=data.get('document_number'),
            # ... mapear campos ...
        )
    
    def get_document_type(self) -> DocumentType:
        return DocumentType.CEDULA_ARGENTINA
    
    def validate_text(self, text: str) -> bool:
        keywords = ['ARGENTINA', 'REPUBLICA', 'DNI']
        return sum(1 for kw in keywords if kw in text.upper()) >= 2
```

### Paso 4: Registrar el Adaptador
En `document_adapters.py`, función `register_all_adapters()`:
```python
DocumentAdapterFactory.register_adapter(
    DocumentType.CEDULA_ARGENTINA, 
    CedulaArgentinaAdapter()
)
```

## Estructura del Proyecto

```
OCR/
├── main.py                    # API REST con patrón Adapter
├── document_adapter.py        # Interfaces del patrón Adapter
├── document_adapters.py       # Adaptadores específicos por país
├── ocr_processor.py           # Motor OCR (PaddleOCR)
├── ocr_parsers.py             # Lógica de parsing por documento
├── test_documentos.py         # Script de pruebas simplificado
├── test_ocr.py                # Script de pruebas completo
├── install.sh                 # Script de instalación
├── start_server.sh            # Script para iniciar servidor
├── requirements.txt           # Dependencias Python
├── README.md                  # Esta documentación
├── samples/                   # Imágenes de prueba
│   ├── cedula.png            # Cédula Colombia
│   ├── cedula-chile.jpg      # Cédula Chile
│   ├── cedula-eeuu.png       # Green Card (EE.UU.)
│   ├── cedula-peruana.jpg    # DNI Perú
│   ├── soat.jpg              # SOAT Colombia
│   └── targeta.png           # Tarjeta de Propiedad Colombia
└── venv/                      # Entorno virtual Python
```

## Componentes Técnicos

### `ocr_processor.py`
- Inicializa PaddleOCR
- Preprocesa imágenes (escala de grises, filtro mediana)
- Extrae texto de imágenes

### `ocr_parsers.py`
Parsers específicos optimizados para cada país:
- `parse_soat_paddle()` - SOAT Colombia
- `parse_cedula()` - Cédula Colombia
- `parse_licencia_transito()` - Tarjeta de Propiedad Colombia
- `parse_cedula_chile()` - Cédula Chile
- `parse_greencard_usa()` - Green Card EE.UU.
- `parse_dni_peru()` - DNI Perú

### `document_adapter.py`
- `DocumentData` - Estructura unificada de datos
- `DocumentAdapter` - Interfaz abstracta para adaptadores
- `DocumentAdapterFactory` - Factory pattern para gestión
- `DocumentProcessor` - Procesador principal

### `document_adapters.py`
Implementaciones concretas por país:
- `SOATAdapter`, `CedulaAdapter`, `LicenciaTransitoAdapter`
- `CedulaChileAdapter`, `GreenCardAdapter`, `DNIPeruAdapter`

## Limitaciones y Precisión

### Precisión por País
- ** Colombia**: Excelente - Parsers altamente optimizados
- ** Chile**: Buena - Extrae información básica correctamente
- ** EE.UU.**: Buena - Campos principales con alta precisión
- ** Perú**: Buena - Información clave extraída correctamente

### Consideraciones Generales
- La precisión depende de la calidad de la imagen
- Funciona mejor con imágenes de alta resolución (>300 DPI)
- Los documentos deben estar bien iluminados y sin distorsión
- El OCR puede tener errores en fechas o caracteres especiales

## Solución de Problemas

### El OCR no extrae datos correctamente
1. Verifica que la imagen sea clara y legible
2. Asegúrate de que el documento esté bien iluminado
3. Prueba con diferentes imágenes del mismo tipo de documento

### Error al iniciar el servidor
1. Verifica que el entorno virtual esté activado
2. Confirma que todas las dependencias estén instaladas: `pip install -r requirements.txt`
3. Asegúrate de que el puerto 8000 no esté en uso

### PaddleOCR da errores
1. Asegúrate de tener suficiente memoria RAM
2. Verifica que las dependencias de PaddleOCR estén correctamente instaladas
3. Ejecuta `./install.sh` para reinstalar dependencias

## Mejoras Futuras

### Prioridad Alta
- Mejorar precisión de campos específicos
- Agregar validación de formatos (fechas, números)
- Implementar corrección automática de errores OCR

### Prioridad Media
- Agregar más países (Argentina, México, Ecuador, Brasil, España)
- Implementar cache de resultados
- Crear tests unitarios automatizados
- Agregar logging detallado

### Prioridad Baja
- Autenticación a la API
- Rate limiting
- Soporte multiidioma

## Notas Técnicas

### Preprocesamiento de Imágenes
El sistema aplica:
- Conversión a escala de grises
- Filtro de mediana para reducir ruido
- Esto mejora significativamente la precisión del OCR

### Parsers Inteligentes
Los parsers están optimizados para:
- Procesar texto línea por línea
- Manejar errores comunes de OCR
- Detectar patrones de formato de tabla
- Validar datos extraídos

## Licencia

Este proyecto usa componentes open source:
- **PaddleOCR** - Apache 2.0 License
- **FastAPI** - MIT License


