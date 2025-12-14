

import os
import json
import pandas as pd
import requests
from io import BytesIO
from PIL import Image
from ultralytics import YOLO

EXCEL_INPUT_PATH = r"C:\Users\bhara\Desktop\EcoInnovators-Rooftop-PV\input_coordinates.xlsx"
MODEL_PATH = r"C:\Users\bhara\Desktop\EcoInnovators-Rooftop-PV\solar_project_artifacts\solar_main\yolov8x_baseline2\weights\best.pt"
OUTPUT_JSON_PATH = r"C:\Users\bhara\Desktop\EcoInnovators-Rooftop-PV\final_output.json"

ZOOM = 18
IMAGE_SIZE = 640

AVG_PANEL_AREA_SQFT = 18.3
AVG_PANEL_CAPACITY_KW = 0.55


assert os.path.exists(EXCEL_INPUT_PATH), " Excel file not found"
assert os.path.exists(MODEL_PATH), " best.pt not found"


model = YOLO(MODEL_PATH)
print("✅ YOLO model loaded (best.pt)")


def fetch_satellite_image(lat, lon):
    url = (
        f"https://maps.googleapis.com/maps/api/staticmap?"
        f"center={lat},{lon}&zoom={ZOOM}&size={IMAGE_SIZE}x{IMAGE_SIZE}"
        f"&maptype=satellite"
    )
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        return Image.open(BytesIO(r.content)).convert("RGB")
    except:
        return None


def classify_site(panel_count):
    if panel_count >= 20:
        return "INDUSTRIAL"
    elif panel_count >= 8:
        return "COMMERCIAL"
    elif panel_count >= 2:
        return "RESIDENTIAL"
    elif panel_count == 1:
        return "LOW_POTENTIAL"
    else:
        return "NO_SOLAR_DETECTED"


df = pd.read_excel(EXCEL_INPUT_PATH)

required_cols = {"latitude", "longitude"}
assert required_cols.issubset(df.columns), "❌ Excel must have latitude & longitude columns"

results = []


for _, row in df.iterrows():
    sample_id = int(row["sample_id"]) if "sample_id" in row else None
    lat = float(row["latitude"])
    lon = float(row["longitude"])

    print(f"\nProcessing → ({lat}, {lon})")

    img = fetch_satellite_image(lat, lon)

    if img is None:
        results.append({
            "sample_id": sample_id,
            "latitude": lat,
            "longitude": lon,
            "solar_panel_detected": False,
            "number_of_panels": 0,
            "estimated_rooftop_area_sqft": 0.0,
            "estimated_capacity_kw": 0.0,
            "site_classification": "IMAGE_FETCH_FAILED"
        })
        continue

    yolo_result = model(img, conf=0.35, iou=0.5)[0]
    panel_count = len(yolo_result.boxes) if yolo_result.boxes is not None else 0

    area_sqft = round(panel_count * AVG_PANEL_AREA_SQFT, 2)
    capacity_kw = round(panel_count * AVG_PANEL_CAPACITY_KW, 2)

    results.append({
        "sample_id": sample_id,
        "latitude": lat,
        "longitude": lon,
        "solar_panel_detected": panel_count > 0,
        "number_of_panels": panel_count,
        "estimated_rooftop_area_sqft": area_sqft,
        "estimated_capacity_kw": capacity_kw,
        "site_classification": classify_site(panel_count)
    })


    json.dump(results, f, indent=2)

print("\n===================================================")
print(f" JSON OUTPUT SAVED TO:\n{OUTPUT_JSON_PATH}")
print("===================================================")
print(json.dumps(results, indent=2))

