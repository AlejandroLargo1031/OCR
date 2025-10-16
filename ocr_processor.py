from paddleocr import PaddleOCR
import cv2
import numpy as np

# Inicializar OCR una sola vez (español)
ocr = PaddleOCR(lang='es')

def preprocess_image(image_path):
    """
    Mejora la imagen antes del OCR aplicando escala de grises y filtro de mediana.
    Esto ayuda a reducir ruido y mejorar la precisión del OCR.
    """
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"No se pudo leer la imagen: {image_path}")
    
    # Convertir a escala de grises
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Aplicar filtro de mediana para reducir ruido
    blur = cv2.medianBlur(gray, 3)
    
    return blur

def extract_text_paddle(image_path):
    """
    Extrae texto de una imagen usando PaddleOCR.
    
    Args:
        image_path: Ruta a la imagen para procesar
        
    Returns:
        str: Texto extraído de la imagen
        
    Raises:
        ValueError: Si la imagen no se puede leer o no contiene texto
    """
    # Ejecutar OCR directamente con la ruta de la imagen
    result = ocr.predict(image_path)
    
    # Validar resultado
    if not result or len(result) == 0:
        return ""
    
    # Obtener el OCRResult (primer elemento)
    ocr_result = result[0]
    
    # Extraer textos reconocidos
    if 'rec_texts' in ocr_result:
        text_lines = ocr_result['rec_texts']
        full_text = "\n".join(text_lines)
        return full_text
    
    return ""
