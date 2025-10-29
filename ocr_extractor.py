from PIL import Image
import pytesseract

def extract_text_from_image(image_file):
    """
    Fallback OCR using basic pytesseract + PIL.
    Used only if preprocessing approach fails.
    """
    try:
        image = Image.open(image_file)
        text = pytesseract.image_to_string(image).strip()
        return text if text else "⚠️ No readable text found."
    except Exception as e:
        return f"❌ OCR Fallback Error: {str(e)}"

