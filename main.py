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

import cv2
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
import numpy as np
import pydicom

app = FastAPI(
    title="Image Processing for Body Composition",
    description="Fast and privacy-compliant body composition metrics from routine hospital CT scans.",
)

PHI_TAGS = [
    "PatientName",
    "PatientID",
    "PatientBirthDate",
    "PatientSex",
    "InstitutionName",
    "AccessionNumber",
    "StudyDate",
    "SeriesDate",
]


@app.get("/")
def home():
    return {"Message": "This is home Page"}


@app.get("/health-status")
def health():
    return {"status": "healthy"}


@app.post("/upload-image")
async def upload_Image(
    file: UploadFile = File(...),
    height_cm: float = Form(165.0, gt=50, lt=250, description="Patient height in cm"),
):
    try:
        img = pydicom.dcmread(file.file, force=True)
        mod = getattr(img, "Modality", None)
        if mod != "CT":
            raise HTTPException(status_code=400, detail="Invalid DICOM file")

        # 1. Read safe metadata before scrubbing
        sex = str(getattr(img, "PatientSex", "Unknown")).strip().upper()
        body_part = str(getattr(img, "BodyPartExamined", "Unknown")).strip().upper()
        spacing = getattr(img, "PixelSpacing", [1.0, 1.0])

        # 2. Scrub PHI tags
        removed = []
        for i in PHI_TAGS:
            if i in img:
                delattr(img, i)
                removed.append(i)

        # 3. Convert to Hounsfield Units (handles SIEMENS files missing RescaleIntercept)
        raw_pixels = img.pixel_array.astype(np.float32)
        slope = float(getattr(img, "RescaleSlope", 1.0))
        default_intercept = -1024.0 if raw_pixels.min() >= 0 else 0.0
        intercept = float(getattr(img, "RescaleIntercept", default_intercept))
        hu_image = (raw_pixels * slope) + intercept

        # 4. OpenCV Tissue Segmentation (Skeletal Muscle & Fat)
        muscle_mask = ((hu_image >= -29) & (hu_image <= 150)).astype(np.uint8) * 255
        fat_mask = ((hu_image >= -190) & (hu_image <= -30)).astype(np.uint8) * 255

        kernel = np.ones((3, 3), np.uint8)
        muscle_mask = cv2.morphologyEx(muscle_mask, cv2.MORPH_OPEN, kernel)
        fat_mask = cv2.morphologyEx(fat_mask, cv2.MORPH_OPEN, kernel)

        # 5. Physical Area (cm²) & Skeletal Muscle Index (SMI)
        pixel_area_mm2 = float(spacing[0]) * float(spacing[1])
        sma_cm2 = round(
            (int(np.count_nonzero(muscle_mask)) * pixel_area_mm2) / 100.0, 2
        )
        fat_cm2 = round((int(np.count_nonzero(fat_mask)) * pixel_area_mm2) / 100.0, 2)

        height_m = height_cm / 100.0
        smi = round(sma_cm2 / (height_m**2), 2)

        # Clinical cutoff (Thoracic Chest vs. Lumbar Abdomen)
        if body_part == "CHEST":
            cutoff = 42.6 if sex == "M" else 30.6
        else:
            cutoff = 52.4 if sex == "M" else 38.5

        sarcopenia_risk = smi < cutoff if sex in ("M", "F") else None

        return {
            "filename": file.filename,
            "modality": mod,
            "sex": sex,
            "body_part": body_part,
            "removed_phi_tags": removed,
            "body_composition": {
                "skeletal_muscle_area_cm2": sma_cm2,
                "adipose_area_cm2": fat_cm2,
                "skeletal_muscle_index_smi": smi,
                "clinical_cutoff_smi": cutoff,
                "sarcopenia_risk": sarcopenia_risk,
            },
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Client Side Error: {str(e)}")
