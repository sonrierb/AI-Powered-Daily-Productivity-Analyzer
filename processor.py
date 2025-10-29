import cv2
import pytesseract
import numpy as np

def preprocess_image(image_path):
    img = cv2.imread(image_path)

    img = cv2.resize(img, None, fx=1.5, fy=1.5)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 3)

    _, thresh = cv2.threshold(gray, 0, 255,
                              cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
    sharp = cv2.filter2D(thresh, -1, kernel)

    return sharp


def ocr_image(image_path):
    clean_img = preprocess_image(image_path)
    config = "--oem 3 --psm 6"
    text = pytesseract.image_to_string(clean_img, config=config)
    return text.strip()
