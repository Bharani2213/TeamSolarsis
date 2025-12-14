## System Architecture

The system follows a modular pipeline architecture:

1. **Input Layer**
   - Excel file containing latitude and longitude coordinates

2. **Satellite Imagery Layer**
   - Fetches satellite images using ESRI World Imagery or Google Static Maps API

3. **Detection Layer**
   - YOLOv8 model detects rooftop solar panels from the images

4. **Estimation Layer**
   - Computes rooftop area based on detected panels
   - Estimates solar capacity using standard panel assumptions

5. **Classification Layer**
   - Classifies the site based on detected solar potential

6. **Output Layer**
   - Results exported as structured JSON file

### Data Flow
