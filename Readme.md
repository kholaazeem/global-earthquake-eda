# 🚨 Global Seismic Telemetry & Exploratory Data Analysis (1965–2016)

An end-to-end **Exploratory Data Analysis (EDA)** and interactive **Streamlit Tactical Command Dashboard** examining **23,412 significant global seismic events** (Magnitude ≥ 5.5) recorded by the United States Geological Survey (USGS) from **1965 to 2016**.

### 🌐 Live Interactive Dashboard
👉 **[Launch SEISMO-HUD Live App on Streamlit Cloud](https://global-earthquake-eda-k7daqwbwxhzewnrzsgssgz.streamlit.app/)**
📊 **[View Project Presentation on Google Slides](https://docs.google.com/presentation/d/1R5JpC1x5ZkUWxBOnqPz4_LdPdAb4v6hGmIOGPD2fCpU/edit?usp=sharing)**

---

## 📌 Project Overview
This project investigates global earthquake intensity, focal depth regimes, historical recording trends, and tectonic plate-boundary clustering across 52 years of USGS seismic records:
* **Dataset Source:** [USGS Significant Earthquakes, 1965–2016 (Kaggle)](https://www.kaggle.com/datasets/usgs/earthquake-database)
* **Cleaned Shape:** `23,412` rows × `15` engineered & cleaned columns (`Year` and `Depth Zone` added)
* **Tech Stack:** `Python`, `Pandas`, `NumPy`, `Matplotlib`, `Seaborn`, `Plotly`, `Streamlit`

---

## 🔍 Key EDA Findings
1. **Typical Magnitude & Depth Profile:** Significant global earthquakes cluster tightly between **5.5 and 6.2 Mw** (Median = **5.70**, Mean = **5.88**) and occur primarily in the shallow crust (Median Depth = **33.0 km**).
2. **Depth Does Not Predict Magnitude:** With a Pearson correlation of **r = 0.023**, focal depth shows virtually zero linear relationship with earthquake magnitude—both shallow crustal events and deep subduction events (`300–700 km`) can produce M8.0+ mega-quakes.
3. **Historical Recording Surge:** Annual recorded events increased steadily from ~234–350/year in the late 1960s to a peak of **713 events in 2011** (driven by the 2011 Tōhoku M9.1 earthquake sequence and expanded global seismic networks).
4. **Geospatial Concentration:** Over **80%** of recorded earthquakes and nearly all M8.0+ events concentrate along the **Circum-Pacific "Ring of Fire"** and the **Alpide-Himalayan Belt**.

---

## 🛠️ Dashboard Features (`app.py`)
* **Sidebar Telemetry Controls:** Interactive sliders for **Observation Year Range** and **Magnitude Threshold**, plus dropdown selectors for **Event Classification** and **Focal Depth Regime**.
* **Executive KPI Telemetry Cards:** Dynamic metrics displaying **Total Events**, **Peak Magnitude**, **Median Depth**, and **Most Active Year**.
* **6 Interactive Plotly Visualizations:**
  1. Global Epicenter Hotspot Map (Natural Earth projection)
  2. Annual Seismic Frequency Waveform (`1965–2016`)
  3. Magnitude Frequency Distribution Histogram
  4. Magnitude Quartiles & Outliers across Tectonic Depth Zones (Box Plot)
  5. Focal Depth vs. Magnitude Scatter Plot
  6. Numeric Feature Correlation Matrix Heatmap
* **Raw Archive Explorer:** Toggleable checkbox to inspect and sort the filtered seismic dataset.

---

## 📂 Repository Structure
```text
global-earthquake-eda/
├── .streamlit/
│   └── config.toml          # Custom dark tactical theme configuration
├── app.py                   # Main Streamlit dashboard application
├── database.csv             # USGS Significant Earthquakes dataset (1965–2016)
├── earthquake_eda.ipynb     # Complete Google Colab / Jupyter EDA notebook
├── requirements.txt         # Python dependencies for Streamlit Cloud
├── .gitignore               # Ignored cache, environment, and OS files
└── README.md                # Project documentation and live app link
