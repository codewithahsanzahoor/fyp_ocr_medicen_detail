from pdf2image import convert_from_path
import pytesseract
import utils
from parser_patient_details import PatientDetailsParser
from parser_prescription import PrescriptionParser
from parser_ocr_medicine_info import ocr_medicine_info_parser
from parser_ocr_general import ocr_general_parser

import numpy as np
import os

import cv2


POPPLER_PATH = r"C:/Program Files/poppler-24.07.0-ocr/Library/bin"
TESSERACT_ENGINE_PATH = r"C:/Program Files/Tesseract-OCR/tesseract.exe"
pytesseract.pytesseract.tesseract_cmd = TESSERACT_ENGINE_PATH



def extract(file_path, file_format):
    # 1. extracting text from pdf file
    pages = convert_from_path(file_path, poppler_path=POPPLER_PATH)
    document_text = ""

    for page in pages:
        processed_image = utils.preprocess_image(page)
        text = pytesseract.image_to_string(processed_image, lang="eng")
        document_text = document_text + "\n" + text
        print(document_text)

    # 2. extract fields from text
    if file_format == "prescription":
        extracted_data = PrescriptionParser(document_text).parse()

    elif file_format == "patient_details":
        extracted_data = PatientDetailsParser(document_text).parse()

    elif file_format == "ocr_general":
        extracted_data = ocr_general_parser(document_text).parse()

    elif file_format == "ocr_medicine_info":
        extracted_data = ocr_medicine_info_parser(document_text).parse()
        print(extracted_data)
    
    else:
        raise Exception(f"Invalid file format extractor.py: {file_format}")
    
    return extracted_data


if __name__ == "__main__":
    text = """
    Dr John Smith, M.D
    2 Non-Important Street,
    New York, Phone (000)-111-2222

    Name: Marta Sharapova Date: 5/11/2022

    Address: 9 tennis court, new Russia, DC

    Prednisone 20 md
    Lialda 2.4 gram

    Directions:

    Prednisone, Taper 5 mg every 3 days,
    Finish in 2.5 weeks 7
    Lialda - take 2 pill everyday for 1 month

    Refill: _2_times
    """

    previous_directory = os.path.dirname(__file__)
    current_directory = os.path.dirname(previous_directory)
    pdf_path = os.path.join(current_directory, "resources", "prescription", "pre_2")

    extracted_data = extract(pdf_path, "ocr_medicine_info")
    print(extracted_data)
