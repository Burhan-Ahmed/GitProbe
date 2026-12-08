# NutriScan-DICOM: Privacy-First Body Composition & Sarcopenia Triage API

An asynchronous **FastAPI** microservice that automates **L3 abdominal CT body composition analysis** for clinical dietitians and nutritionists. Using deterministic **Hounsfield Unit (HU)** medical physics rather than black-box neural networks, the service strips Protected Health Information (PHI) in memory, segments skeletal muscle and adipose tissue via OpenCV, and computes clinical malnutrition risk metrics (**Skeletal Muscle Index**) aligned with **GDPR** and **EU AI Act** transparency standards.

---

## 🎯 Problem & Clinical Motivation

- **Manual Bottleneck:** Clinical dietitians spend 15–20 minutes manually tracing muscle and fat areas on routine abdominal CT scans to screen oncology, geriatric, and ICU patients for **sarcopenia** (severe muscle wasting).
- **Privacy Risk (GDPR):** Raw `.dcm` files embed patient names, birthdates, and hospital IDs inside DICOM headers, preventing safe upload to external tools.
- **Zero Black-Box Uncertainty:** Instead of opaque deep learning models, this service uses standardized CT attenuation physics (`-29 to +150 HU` for skeletal muscle; `-190 to -30 HU` for adipose tissue) to deliver fully explainable, reproducible area measurements.

---

## 🏗️ System Architecture & Processing Pipeline

```text
[Client / EHR] ──POST /scans/analyze──▶ [FastAPI Gateway]
                                              │
                             1. In-Memory PHI Scrubbing (pydicom)
                             2. Enqueue Job (Redis + Celery)
                                              ▼
                                      [Async Worker]
                                              │
                             3. HU Calibration & OpenCV Masking
                             4. SMI Calculation & ESPEN Triage
                             5. Overlay & PDF Report Generation
                                              ▼
                             [MinIO Object Store & PostgreSQL]
```

1. **GDPR Anonymization:** Strips `PatientName`, `PatientID`, `PatientBirthDate`, and institution tags in memory prior to storage, retaining only physical calibration metadata (`PixelSpacing`, `RescaleSlope`, `RescaleIntercept`).
2. **Hounsfield Unit Calibration:** Converts raw scanner pixel matrices into standardized HU density values:
   $$\text{HU} = (\text{Pixel Value} \times \text{RescaleSlope}) + \text{RescaleIntercept}$$
3. **Deterministic Tissue Segmentation:** Isolates skeletal muscle and adipose tissue via OpenCV thresholding and contour filtering (removing external scanner artifacts).
4. **Nutritional Risk Scoring:** Computes physical cross-sectional area ($\text{cm}^2$) using `PixelSpacing` and normalizes by patient height ($\text{m}^2$) to calculate **Skeletal Muscle Index (SMI)** against sex-specific sarcopenia cutoffs (`< 52.4 cm²/m²` male, `< 38.5 cm²/m²` female).

---

## 🛠️ Tech Stack

- **Backend & Async Queue:** Python 3.11, FastAPI, Pydantic v2, Celery, Redis
- **Medical Imaging & Math:** `pydicom`, OpenCV (`opencv-python-headless`), NumPy
- **Storage & Reporting:** PostgreSQL (audit logs), MinIO (S3-compatible object storage), ReportLab (clinical PDF export)
- **Security & DevOps:** OAuth2 / JWT Role-Based Access Control (`clinician` vs. `auditor`), Docker, `docker-compose`, `pytest`

---

## 🚀 Quick Start

```bash
# 1. Clone repository
git clone https://github.com
cd nutriscan-dicom

# 2. Launch FastAPI, Celery worker, Redis, PostgreSQL, and MinIO
docker-compose up --build -d

# 3. Access interactive Swagger API docs
open http://localhost:8000/docs
```

---

## 📡 Core API Endpoints

| Method | Endpoint                 | Description                                                                                                               |
| :----- | :----------------------- | :------------------------------------------------------------------------------------------------------------------------ |
| `POST` | `/api/v1/auth/token`     | Authenticates user and issues role-scoped JWT token.                                                                      |
| `POST` | `/api/v1/scans/analyze`  | Accepts `.dcm` CT slice + `height_cm` & `sex`; scrubs PHI and queues job (`202 Accepted`).                                |
| `GET`  | `/api/v1/scans/{job_id}` | Returns `SMA (cm²)`, `SMI (cm²/m²)`, sarcopenia risk flag, and pre-signed URLs for the tissue overlay PNG and PDF report. |
| `GET`  | `/api/v1/audit/logs`     | Exposes immutable GDPR access and processing audit trails (`auditor` role only).                                          |

---

## 📊 Dataset & Validation

- **Source Data:** Abdominal `CT` slices from [The Cancer Imaging Archive (TCIA)](https://cancerimagingarchive.net) (`Pancreas-CT` & `SAROS` collections).
- **Validation Methodology:** Only `Modality == "CT"` files are ingested by the API. Radiologist-annotated `Modality == "SEG"` files are reserved exclusively for offline `pytest` benchmarking to evaluate **Dice Similarity Coefficient (DSC)** and **Area Error (%)** against ground-truth masks.

---

## ⚠️ Limitations & Future Work

- **Slice Selection:** Currently assumes the uploaded axial slice is pre-selected at the **L3 lumbar vertebra** level; future releases will add automated L3 vertebral landmark detection.
- **Visceral vs. Subcutaneous Separation:** Current adipose masking measures total abdominal fat; abdominal wall contour detection is planned to separate visceral (VAT) from subcutaneous (SAT) compartments.
