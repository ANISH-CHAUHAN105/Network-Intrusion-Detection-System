# NIDS Project – Technical Reference & Handover

**Project:** Network Intrusion Detection System Using Machine Learning  
**Dataset:** CICIDS2017  
**Current Stage:** Functional CSV-based prototype  
**Last Updated:** 12 December 2026

## 1. Technologies and Tools Used

| Tool / Technology | Version / Details | Purpose |
|---|---|---|
| Python | 3.11.17 | Main programming language |
| VS Code | Version not recorded | Code editing |
| Anaconda | Environment management | Python environment |
| JupyterLab | Version not recorded | ML training and preprocessing |
| Streamlit | Version not recorded | Website/dashboard |
| pandas | Installed in NIDS environment | Data processing |
| NumPy | Installed in NIDS environment | Numerical operations |
| scikit-learn | Installed in NIDS environment | Random Forest model |
| Plotly | Installed in NIDS environment | Interactive charts |
| SQLAlchemy | Installed in NIDS environment | Database connection |
| PyMySQL | Installed in NIDS environment | MySQL driver |
| joblib | Installed in NIDS environment | Saving/loading ML model |
| MySQL | Port 3306 | Database |
| MySQL Workbench | Version not recorded | Database management |
| CICFlowMeter | Java-based application | Network flow feature extraction |

**Additional CICFlowMeter setup details:**
- Operating system: Windows 11
- Java: Eclipse Temurin OpenJDK 1.8.0_514 (64-bit)
- Maven: 3.10.3
- Gradle Wrapper: 4.2

Exact Streamlit and Python package versions should be checked from the installed environment rather than assumed.

## 2. Project Directory Structure

Main project location:

`C:\Users\shivansh bisht\Downloads\Network Intrusion Detection System`

```text
Network Intrusion Detection System/
│
├── MachineLearningCSV/
│   └── MachineLearningCSV/
│       └── MachineLearningCVE/
│           └── 8 CICIDS2017 CSV files
│
├── Model/
│   ├── nids_random_forest.pkl
│   └── feature_names.pkl
│
└── Dashboard/
    ├── app.py
    ├── database.py
    ├── predictor.py
    ├── seed_demo_data.py
    ├── requirements.txt
    │
    ├── config/
    │   └── style.py
    │
    ├── components/
    │   ├── metrics.py
    │   └── charts.py
    │
    └── views/
        ├── dashboard.py
        ├── live_monitoring.py
        ├── traffic_analysis.py
        ├── security_alerts.py
        └── model_performance.py
```

### Important files

- `app.py`: Main website entry point, navigation and database data loading.
- `database.py`: MySQL connection using SQLAlchemy.
- `predictor.py`: Loads the trained model and performs predictions.
- `style.py`: Common CSS styling.
- `metrics.py` and `charts.py`: Reusable UI components.
- `views/`: Contains the five dashboard pages.
- `Model/`: Stores the trained model and feature list.

We use `views` instead of `pages` to maintain custom Streamlit navigation.

## 3. Machine Learning Pipeline

We use the CICIDS2017 dataset for supervised binary classification.

### Dataset preparation

| Step | What we did |
|---|---|
| 1 | Loaded all 8 CICIDS2017 CSV files |
| 2 | Combined them into one DataFrame |
| 3 | Removed whitespace from column names |
| 4 | Replaced infinite values with NaN |
| 5 | Removed rows with missing Flow Bytes/s or Flow Packets/s |
| 6 | Removed duplicate records for model training |
| 7 | Corrected corrupted Web Attack labels |
| 8 | Converted original labels into BENIGN and MALICIOUS |
| 9 | Removed 8 constant features |
| 10 | Selected 70 features for training |

### Dataset statistics

- Original records: 2,830,743
- Records after missing/infinite value cleaning: 2,827,876
- Records after duplicate removal: 2,520,798
- Original features: 78
- Features after constant feature removal: 70
- BENIGN: 2,095,057
- MALICIOUS: 425,741

### Model training

**Algorithm:** Random Forest Classifier

Configuration:

- `n_estimators = 100`
- `max_depth = 20`
- `min_samples_leaf = 2`
- `class_weight = balanced_subsample`
- `random_state = 42`
- `n_jobs = -1`

Training procedure:

1. Stratified 80:20 training/testing split.
2. Training subset: 2,016,638 records.
3. Selected 400,000 random records for initial model training.
4. Testing subset: 504,160 records.
5. Trained Random Forest.
6. Evaluated predictions.
7. Saved the trained model and feature names using joblib.

### Current model results

| Metric | Result |
|---|---:|
| Accuracy | 99.88% |
| Precision (Malicious) | 99.57% |
| Recall (Malicious) | 99.70% |
| F1 Score (Malicious) | 99.64% |

These are initial random-split evaluation results. Evaluation on separate capture days is still required to assess generalization.

## 4. How the Website and ML Model Are Connected

Model training and website execution are separate.

We train the model in JupyterLab and save its files in the `Model` directory.

The Streamlit application loads those saved files through `predictor.py`.

### Application workflow

```text
CICIDS2017 Dataset
        |
        v
JupyterLab
        |
        v
Preprocessing and Feature Selection
        |
        v
Random Forest Training
        |
        v
Model Evaluation
        |
        v
Save Model and Feature Names
        |
        v
Streamlit Website
        |
        v
Upload CSV
        |
        v
predictor.py
        |
        v
Validate and Select 70 Features
        |
        v
Random Forest Prediction
        |
        v
BENIGN / MALICIOUS
        |
        v
Display Results
        |
        v
Save to MySQL
```

### Role of important application files

**app.py**
- Loads the CSS.
- Creates sidebar navigation.
- Retrieves traffic and alert records from MySQL.
- Calculates dashboard statistics.
- Opens the selected page.

**predictor.py**
- Loads `nids_random_forest.pkl`.
- Loads `feature_names.pkl`.
- Validates uploaded CSV columns.
- Selects the required 70 features in the correct order.
- Handles invalid numerical values.
- Predicts BENIGN or MALICIOUS.
- Calculates prediction confidence.

**live_monitoring.py**
- Accepts CSV uploads.
- Calls `predict_traffic()` from `predictor.py`.
- Displays prediction results.
- Allows CSV downloads.
- Saves records to MySQL.

The other view files display database records, filters, charts, alerts and model metrics.

## 5. Database Schema and Connection

**Database:** `nids_db`  
**Database:** MySQL  
**Host:** `127.0.0.1`  
**Port:** `3306`  
**Username:** `root`

We use SQLAlchemy with PyMySQL to connect Python to MySQL.

The connection engine is created in:

`Dashboard/database.py`

The main application imports it:

```python
from database import engine
```

SQLAlchemy is used for database queries and pandas is used to load query results into DataFrames.

### Table 1: traffic_logs

Stores all classified network traffic.

| Column | Type |
|---|---|
| id | INT, Primary Key, Auto Increment |
| timestamp | DATETIME |
| source_ip | VARCHAR(45) |
| destination_ip | VARCHAR(45) |
| source_port | INT |
| destination_port | INT |
| protocol | VARCHAR(20) |
| flow_duration | DOUBLE |
| prediction | VARCHAR(50) |
| confidence | FLOAT |

### Table 2: security_alerts

Stores malicious traffic alerts.

| Column | Type |
|---|---|
| id | INT, Primary Key, Auto Increment |
| timestamp | DATETIME |
| source_ip | VARCHAR(45) |
| destination_ip | VARCHAR(45) |
| attack_type | VARCHAR(50) |
| severity | VARCHAR(20) |
| description | TEXT |

### Database workflow

1. User uploads a CSV.
2. ML model predicts traffic classification.
3. All classified records can be saved to `traffic_logs`.
4. Malicious predictions generate corresponding records in `security_alerts`.
5. `app.py` retrieves both tables.
6. Individual dashboard pages display the information.

The database currently stores selected traffic information, not all 70 ML features.

Existing database records should be preserved. Avoid running seed scripts or saving the same CSV again without checking for duplicates.

## 6. Website Pages Implemented

| Page | Functionality |
|---|---|
| Dashboard | Traffic statistics, charts and recent alerts |
| Live Monitoring | CSV upload, ML predictions, confidence and database saving |
| Traffic Analysis | Traffic filters, search, records and CSV export |
| Security Alerts | Alert statistics, severity filters, search and export |
| Model Performance | Accuracy, precision, recall, F1 and confusion matrix |

The website uses custom CSS through `config/style.py`.

Navigation is controlled by `app.py`.

## 7. How to Run the Project

Open PowerShell and navigate to:

```powershell
cd "C:\Users\shivansh bisht\Downloads\Network Intrusion Detection System\Dashboard"
```

Activate the Conda environment:

```powershell
conda activate "C:\Users\shivansh bisht\.conda\envs\NIDS"
```

Run the website:

```powershell
python -m streamlit run app.py
```

Open the local Streamlit URL, normally:

`http://localhost:8501`

MySQL Server must be running before starting the application.

## 8. Work Completed So Far

- CICIDS2017 dataset loaded and cleaned.
- Missing values, infinite values and duplicates handled.
- Binary classification target created.
- 70 model features selected.
- Random Forest model trained and evaluated.
- Model and feature list saved as `.pkl` files.
- MySQL database created.
- `traffic_logs` and `security_alerts` tables created.
- SQLAlchemy and PyMySQL connection implemented.
- Streamlit application developed.
- All five dashboard pages implemented and tested.
- CSV predictions connected to the trained ML model.
- Prediction results can be stored in MySQL.
- Charts, filters, tables and CSV exports implemented.
- Sidebar, styling and navigation polished.
- Initial end-to-end prototype tested.

## 9. Remaining Work / Future Development

### High priority

1. Verify CICFlowMeter output features against the model's 70 required features.
2. Integrate CICFlowMeter-generated flows into the prediction pipeline.
3. Implement actual network packet capture.
4. Test model predictions on newly captured network traffic.
5. Evaluate model generalization using separate capture days.
6. Improve IP address and network metadata storage.

### Other improvements

1. Make model evaluation metrics load dynamically rather than hardcoding them.
2. Add duplicate prevention and upload/batch identifiers to database storage.
3. Move database credentials into environment variables.
4. Consider multiclass classification to identify specific attack categories.
5. Add automatic dashboard refresh and real-time alert updates.
6. Complete final documentation, architecture diagrams and presentation.

## 10. Important Notes for the Next AI Agent

Before making changes, inspect the existing source files and database schema.

Preserve these decisions:

- Python + Streamlit architecture.
- MySQL database.
- Custom navigation using `app.py`.
- `views/` folder instead of `pages/`.
- Separate ML training and website execution.
- Existing Random Forest model and its 70-feature order.
- Existing MySQL records.
- Current binary classification approach.

Do not assume live packet capture or multiclass classification is implemented.

Make changes incrementally, provide exact file paths and verify each change before proceeding.

**Current project status:** Functional CSV-based Machine Learning NIDS prototype.

**Next major milestone:** Connect validated CICFlowMeter network flow extraction to the existing ML prediction and dashboard pipeline.