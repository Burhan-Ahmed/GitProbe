# # Medical Imaging Inference Microservice
# If you want to drop ML/DL models completely and focus purely on strong backend engineering, data processing, and healthcare standards, I recommend building a DICOM Privacy & Automated Anthropometric/Nutrition Report Engine.
# Without deep learning, you can still process medical images (like DEXA or CT slices) using classical image processing (OpenCV/NumPy) or pivot to interoperable clinical data & lab-driven nutrition workflows, which Erasmus selection committees value just as highly as AI.

# Option 1: Classical Image Processing for Body Composition (No ML/DL)

# In abdominal CT scans, different tissues have standardized Hounsfield Unit (HU) density ranges (e.g., skeletal muscle is -29 to +150 HU, fat is -190 to -30 HU). You do not need a neural network to measure them.
# • Problem Solved: Clinical dietitians need fast, privacy-compliant body composition metrics from routine hospital CT scans without waiting for expensive AI software.
# • Input: A raw .dcm CT slice + patient height (cm) and biological sex.
# • Processing (Pure Python + pydicom + OpenCV):
# 	1. Strip all patient-identifying DICOM tags (GDPR compliance).
# 	2. Extract the raw pixel array and convert pixel values to Hounsfield Units using the DICOM RescaleSlope and RescaleIntercept metadata.
# 	3. Apply deterministic HU thresholding and contour masking in OpenCV to calculate exact pixel areas for muscle vs. adipose tissue, multiplying by PixelSpacing (mm²).
# • Output: A color-coded tissue overlay image (.png), exact Skeletal Muscle Index (SMI), Visceral-to-Subcutaneous Fat Ratio, and a downloadable PDF Clinical Nutrition Report (ReportLab or WeasyPrint).

from fastapi import FastAPI, UploadFile
import pydicom

app = FastAPI(
    title="Image Processing for Body Composition",
    description="""
    Fast and privacy-compliant body composition metrics from routine hospital abdominal CT scans without waiting for expensive AI software.
    """,
)


@app.get("/")
def home():
    return {"Message": "This is home Page"}


@app.get("/health-status")
def health():
    return {"info": "I can see about section"}


@app.post("/Upload Image")
def upload_Image(file: UploadFile):
    img = pydicom.dcmread(file)
    if img.Modality == "CT":
        print("Valid Input")

    return {"filename": file.filename}
