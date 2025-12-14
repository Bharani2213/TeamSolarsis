## Methodology

### Data Acquisition
Satellite images are retrieved using publicly available APIs based on input latitude and longitude. A fixed zoom level is used to maintain consistency across locations.

### Solar Panel Detection
A YOLOv8 object detection model is trained on annotated rooftop solar imagery. The model detects individual solar panels in satellite images using bounding boxes.

### Area Estimation
The rooftop solar area is estimated based on the number of detected panels and a standardized average panel footprint.

### Capacity Estimation
Solar capacity is estimated using an average capacity per panel, allowing for a practical approximation without requiring detailed electrical data.

### Site Classification
Sites are classified into categories such as LOW_POTENTIAL, RESIDENTIAL, COMMERCIAL, or INDUSTRIAL based on the number of detected panels.

### Output Generation
Results are compiled into a JSON file that conforms to the challenge’s required output format.
