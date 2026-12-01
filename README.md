#  Damian

### Satellite Image Change Detection & Impact Assessment

Damian is a Python-based computer vision prototype that analyzes before-and-after satellite images to detect surface changes, extract affected regions, and estimate their impact severity using OpenCV and image processing techniques.

##  Features

- **Satellite Image Comparison:** Upload and compare two satellite observations.
- **Automated Change Detection:** Identifies visual differences between images using pixel-based image processing.
- **Region Extraction:** Detects and extracts significant changed regions using contour detection.
- **Impact Assessment:** Classifies detected changes into LOW, MEDIUM, and HIGH severity levels.
- **Change Statistics:** Calculates changed pixels and the percentage of the image affected.
- **Confidence Estimation:** Provides a heuristic confidence indicator based on detected regions.
- **Interactive Dashboard:** Displays image comparisons, detected changes, and impact metrics through Streamlit.

##  Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Image processing and change detection |
| NumPy | Numerical and image array operations |
| Streamlit | Interactive web application |

##  Installation

### 1. Clone the repository

```bash
git clone https://github.com/bargav3005/Damian.git
cd Damian
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

##  Usage

Run the application:

```bash
streamlit run app.py
```

1. Open the application in your browser.
2. Upload the BEFORE satellite image.
3. Upload the AFTER satellite image.
4. Click **Analyze Change**.
5. View detected regions, change masks, and impact assessment results.

##  How It Works

Damian follows a three-stage image analysis pipeline.

### 1. Change Detection
- Resizes images to compatible dimensions.
- Calculates absolute pixel differences.
- Converts the difference image into grayscale.
- Applies binary thresholding.
- Uses morphological operations to reduce noise.

### 2. Impact Region Extraction
- Identifies contours in the generated change mask.
- Filters insignificant regions based on minimum area.
- Extracts bounding coordinates and area measurements.
- Sorts detected regions by area.

### 3. Impact Assessment
- Calculates the total number of changed pixels.
- Estimates the percentage of the image affected.
- Assigns LOW, MEDIUM, or HIGH severity levels.
- Calculates a heuristic confidence indicator.

##  Project Structure

```text
Damian/
│
├── app.py
├── requirements.txt
├── README.md
│
└── core/
    ├── change_detection.py
    ├── impact.py
    │
    └── core/
        └── pipeline.py
```

##  Limitations

- Results depend on image alignment and image quality.
- Lighting and environmental variations can influence detected differences.
- Severity and confidence values are heuristic indicators, not scientifically validated risk measurements.
- The current prototype does not independently predict landslides or provide validated early-warning alerts.

##  Future Improvements

- Integration of rainfall and environmental datasets.
- GIS-based spatial visualization.
- Historical satellite image analysis.
- Machine learning-based change classification.
- Real-time environmental monitoring and alerts.

##  Author

**Bargav**

GitHub: [@bargav3005](https://github.com/bargav3005)

## 📄 License

This project is currently a prototype. License information can be added when a license is selected.
