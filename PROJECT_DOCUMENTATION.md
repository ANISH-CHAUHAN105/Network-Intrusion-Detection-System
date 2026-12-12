# Network Intrusion Detection System (NIDS)
## Complete Technical Documentation & Project Handover

**Project:** Machine Learning-Based Network Intrusion Detection System  
**Dataset:** CICIDS2017  
**Machine Learning Algorithm:** Random Forest Classifier  
**Programming Language:** Python 3.11  
**Dashboard:** Streamlit  
**Database:** MySQL  
**Development Environment:** Windows 11, VS Code, Anaconda  
**Current Classification:** Binary — BENIGN / MALICIOUS  
**Documentation Purpose:** Technical reference, project continuation, and AI-agent handover  
**Last Updated:** 12 December 2026

---

# 1. Project Overview

## 1.1 What are we building?

We are developing a Network Intrusion Detection System (NIDS) using Machine Learning.

A Network Intrusion Detection System monitors network traffic and identifies potentially suspicious or malicious activity.

Network traffic can contain:

- Normal activities, such as browsing websites and accessing online services.
- Malicious activities, such as DDoS attacks, port scanning, botnet traffic, and other network attacks.

Our system uses a trained Random Forest machine learning model to classify network flow records into two categories:

1. **BENIGN:** Normal network traffic.
2. **MALICIOUS:** Potentially malicious network traffic.

The predictions are displayed through a Streamlit dashboard. MySQL stores traffic records and security alerts.

## 1.2 Current project functionality

The current prototype supports:

- Uploading network traffic CSV files.
- Validating and preprocessing uploaded features.
- Predicting whether network traffic is benign or malicious.
- Displaying prediction confidence.
- Displaying traffic classification charts.
- Saving traffic records to MySQL.
- Generating security alert records for malicious traffic.
- Filtering and searching traffic records.
- Filtering and searching security alerts.
- Exporting filtered records as CSV.
- Displaying model evaluation metrics and a confusion matrix.

**Important:** The current system is CSV-based. Automatic live packet capture and continuous real-time network monitoring have not yet been implemented.

---

# 2. Technologies and Tools Used

This section explains which tools we use and why.

## 2.1 Programming language

### Python 3.11.17

Python is the primary programming language used throughout the project.

We use Python for:

- Dataset loading and preprocessing.
- Machine learning model training.
- Model evaluation.
- Prediction on uploaded network traffic.
- Database connectivity.
- Backend logic of the Streamlit application.
- Data visualization.

The project's Conda environment uses Python 3.11.17.

## 2.2 Development tools

| Tool | Purpose |
|---|---|
| Windows 11 | Operating system |
| VS Code | Editing Python files and application development |
| Anaconda Navigator | Managing Python environments and launching JupyterLab |
| JupyterLab | Dataset preprocessing, model training and evaluation |
| PowerShell | Running commands and launching Streamlit |
| MySQL Workbench | Managing and inspecting the database |
| Web browser | Accessing the Streamlit dashboard |

## 2.3 Machine Learning and data-processing libraries

| Library | Purpose |
|---|---|
| pandas | Reading, cleaning and manipulating CSV data |
| NumPy | Numerical operations and sampling |
| scikit-learn | Random Forest, train/test splitting and evaluation |
| joblib | Saving and loading trained model files |

### Important scikit-learn components

- `RandomForestClassifier`: Model used for intrusion detection.
- `train_test_split` / stratified splitting: Dividing data into training and testing subsets.
- `accuracy_score`, `precision_score`, `recall_score`, `f1_score`: Evaluation metrics.
- `confusion_matrix`: Evaluating correct and incorrect classifications.

Our actual training process used stratified random indices with an 80:20 split.

## 2.4 Dashboard libraries

| Library | Purpose |
|---|---|
| Streamlit | Building the web dashboard |
| Plotly | Interactive charts and confusion matrix |
| pandas | Displaying and filtering tabular records |
| SQLAlchemy | Connecting Python to MySQL |
| PyMySQL | MySQL database driver |

## 2.5 Database

### MySQL

We selected MySQL as the database instead of SQLite or MongoDB.

Reasons:

- We have previous experience with MySQL.
- It provides structured relational tables.
- It supports SQL queries and filtering.
- It integrates with Python through SQLAlchemy.
- It can store traffic records and security alerts separately.

We manage the database using MySQL Workbench.

## 2.6 Network traffic feature extraction

### CICFlowMeter

CICFlowMeter is used to extract flow-based network traffic features from packet captures.

It is relevant because the CICIDS2017 dataset contains flow-based features generated using CICFlowMeter.

Our CICFlowMeter setup work included:

- Installing a compatible 64-bit Java environment.
- Installing and configuring Maven.
- Building the CICFlowMeter project using its Gradle wrapper.
- Installing the jNetPcap dependency.
- Verifying that the graphical application opens.

**Current status:** CICFlowMeter is installed and opens. We have not integrated automatic packet capture or live feature extraction into the Streamlit application.

We also compared generated CSV features with the original CICIDS2017 dataset and noticed differences in some feature distributions. Therefore, we must not assume that any arbitrary CICFlowMeter output is directly interchangeable with the original training dataset.

---

# 3. Project Directory Structure

## 3.1 Main project directory

The current project is located at:

`C:\Users\shivansh bisht\Downloads\Network Intrusion Detection System`

The project contains the dataset, model files, dashboard application and other supporting files.

The following is the logical project structure based on the current implementation:

```text
Network Intrusion Detection System/
│
├── MachineLearningCSV/
│   └── MachineLearningCSV/
│       └── MachineLearningCVE/
│           ├── Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv
│           ├── Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv
│           ├── Friday-WorkingHours-Morning.pcap_ISCX.csv
│           ├── Monday-WorkingHours.pcap_ISCX.csv
│           ├── Thursday-WorkingHours-Afternoon-Infilteration.pcap_ISCX.csv
│           ├── Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv
│           ├── Tuesday-WorkingHours.pcap_ISCX.csv
│           └── Wednesday-workingHours.pcap_ISCX.csv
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
    │   ├── __init__.py
    │   └── style.py
    │
    ├── components/
    │   ├── __init__.py
    │   ├── metrics.py
    │   └── charts.py
    │
    └── views/
        ├── __init__.py
        ├── dashboard.py
        ├── live_monitoring.py
        ├── traffic_analysis.py
        ├── security_alerts.py
        └── model_performance.py
```

This is the documented logical structure. Before moving or renaming files, verify the actual folders on disk.

## 3.2 Explanation of important directories

### MachineLearningCSV

Contains the original CICIDS2017 CSV dataset files.

We used all eight CSV files for model development.

### Model

Contains the trained machine learning artifacts.

**nids_random_forest.pkl**

Contains the serialized Random Forest classifier.

**feature_names.pkl**

Contains the ordered list of 70 features expected by the trained model.

The feature order is important. Uploaded CSV data must be arranged using this saved feature list before prediction.

### Dashboard

Contains the entire Streamlit web application.

### config/

Contains shared configuration and CSS styling.

`style.py` contains the `load_css()` function used to apply common styling across the dashboard.

### components/

Contains reusable UI components.

- `metrics.py`: Reusable metric-card functionality.
- `charts.py`: Reusable Plotly chart functions.

### views/

Contains individual dashboard pages.

We use the name `views` instead of `pages` because Streamlit automatically treats a folder named `pages` as a multipage application directory. We want to control navigation ourselves through the sidebar in `app.py`.

---

# 4. Dataset: CICIDS2017

## 4.1 Dataset source

We use the CICIDS2017 dataset developed by the Canadian Institute for Cybersecurity.

The dataset contains network traffic representing benign activity and multiple attack categories.

It includes traffic from different capture days and attack scenarios.

## 4.2 Original dataset structure

After combining all eight CSV files:

| Property | Value |
|---|---:|
| Original records | 2,830,743 |
| Total columns | 79 |
| Feature columns | 78 |
| Target column | Label |
| Original classes | 15 |

The 78 feature columns describe network flow characteristics.

Examples include:

- Flow Duration
- Total Fwd Packets
- Total Backward Packets
- Flow Bytes/s
- Flow Packets/s
- Flow IAT Mean
- Fwd Packet Length Mean
- Bwd Packet Length Mean
- SYN Flag Count
- ACK Flag Count
- Average Packet Size

The `Label` column identifies the original traffic category.

## 4.3 Why this dataset?

We selected CICIDS2017 because:

- It contains both benign and malicious traffic.
- It includes several attack categories.
- It provides flow-based network features.
- It is commonly used for intrusion detection research.
- It is suitable for supervised machine learning.

---

# 5. Dataset Preprocessing

Preprocessing was performed in JupyterLab using pandas and NumPy.

We retained the original cleaned DataFrame separately from the deduplicated modelling DataFrame.

## Step 1: Load all CSV files

All eight CSV files were loaded using pandas.

Conceptually:

```python
import pandas as pd
import glob

files = glob.glob("MachineLearningCVE/*.csv")

data = pd.concat(
    [pd.read_csv(file) for file in files],
    ignore_index=True
)
```

The actual dataset path used was:

`MachineLearningCSV\MachineLearningCSV\MachineLearningCVE`

After loading, we obtained 2,830,743 records.

## Step 2: Normalize column names

Some column names contained extra whitespace.

We removed leading and trailing whitespace:

```python
data.columns = data.columns.str.strip()
```

This ensures that feature names remain consistent.

## Step 3: Handle missing values

We found:

- 1,358 missing values in `Flow Bytes/s`.
- 1,509 infinite values in `Flow Bytes/s`.
- 2,867 infinite values in `Flow Packets/s`.

We replaced positive and negative infinity with NaN:

```python
import numpy as np

data.replace(
    [np.inf, -np.inf],
    np.nan,
    inplace=True
)
```

Then we removed records with missing values in either of the two affected features:

```python
data.dropna(
    subset=["Flow Bytes/s", "Flow Packets/s"],
    inplace=True
)
```

After this step:

**Remaining records: 2,827,876**

We checked that no missing or infinite values remained in the cleaned dataset.

## Step 4: Remove duplicate records

We identified 307,078 exact duplicate rows.

Instead of overwriting the cleaned original DataFrame, we created a separate modelling DataFrame:

```python
data_model = data.drop_duplicates().copy()
```

After removing duplicates:

**Remaining unique records: 2,520,798**

This separate DataFrame was used for model development.

## Step 5: Correct corrupted labels

Some Web Attack labels contained a replacement character because of text encoding problems.

We corrected these labels:

```python
data_model["Label"] = data_model["Label"].replace({
    "Web Attack � Brute Force": "Web Attack – Brute Force",
    "Web Attack � Sql Injection": "Web Attack – Sql Injection",
    "Web Attack � XSS": "Web Attack – XSS"
})
```

This was done to keep the original attack labels consistent.

## Step 6: Convert multiclass labels to binary labels

The original dataset has 15 traffic classes.

Our initial model is a binary classifier.

We created a new target column called `Binary_Label`.

The conversion was:

- `BENIGN` remains `BENIGN`.
- Every other original label becomes `MALICIOUS`.

Conceptually:

```python
data_model["Binary_Label"] = (
    data_model["Label"]
    .apply(
        lambda x: "BENIGN"
        if x == "BENIGN"
        else "MALICIOUS"
    )
)
```

Result:

| Class | Records | Percentage |
|---|---:|---:|
| BENIGN | 2,095,057 | 83.11% |
| MALICIOUS | 425,741 | 16.89% |
| Total | 2,520,798 | 100% |

This binary conversion makes the initial detection task simpler.

## Step 7: Separate features and target

We removed the original `Label` and new `Binary_Label` columns from the input features.

```python
X = data_model.drop(
    columns=["Label", "Binary_Label"]
)

y = data_model["Binary_Label"]
```

Here:

- `X` contains network traffic features.
- `y` contains the binary classification target.

Initially, X had 78 features.

## Step 8: Identify and remove constant features

We identified eight features that had only one unique value throughout the modelling dataset:

```python
constant_features = [
    "Bwd PSH Flags",
    "Bwd URG Flags",
    "Fwd Avg Bytes/Bulk",
    "Fwd Avg Packets/Bulk",
    "Fwd Avg Bulk Rate",
    "Bwd Avg Bytes/Bulk",
    "Bwd Avg Packets/Bulk",
    "Bwd Avg Bulk Rate"
]
```

Constant features do not provide useful variation for classification.

We removed them:

```python
X = X.drop(columns=constant_features)
```

Final feature count:

**78 original features - 8 constant features = 70 features**

The model therefore uses 70 numerical input features.

## Step 9: Train/test split

We divided the deduplicated dataset into training and testing subsets using stratified random indices.

Configuration:

- Training proportion: 80%.
- Testing proportion: 20%.
- Random state: 42.
- Stratification: Binary target labels.

Results:

| Dataset | Records |
|---|---:|
| Training subset | 2,016,638 |
| Testing subset | 504,160 |
| Total | 2,520,798 |

The class proportions were preserved during splitting.

For the first model, we selected a random sample of 400,000 records from the training subset.

The test subset remained separate.

**Important:** We trained on 400,000 records, not the entire 2,016,638-record training subset.

---

# 6. Machine Learning Model Training

## 6.1 Algorithm selected: Random Forest

We use the Random Forest classification algorithm from scikit-learn.

Random Forest is an ensemble learning algorithm that combines multiple decision trees.

Each tree makes a prediction, and the final prediction is based on the combined decisions of the trees.

### Why Random Forest?

- Works well with numerical tabular data.
- Can model nonlinear relationships.
- Combines multiple decision trees.
- Provides class predictions and prediction probabilities.
- Does not require extensive feature scaling for this implementation.

## 6.2 Model configuration

Our current model uses:

```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=20,
    min_samples_leaf=2,
    class_weight="balanced_subsample",
    random_state=42,
    n_jobs=-1
)
```

Explanation:

| Parameter | Value | Purpose |
|---|---|---|
| n_estimators | 100 | Number of decision trees |
| max_depth | 20 | Maximum tree depth |
| min_samples_leaf | 2 | Minimum samples at a leaf |
| class_weight | balanced_subsample | Adjusts class weights for each tree's bootstrap sample |
| random_state | 42 | Reproducibility |
| n_jobs | -1 | Uses available CPU cores |

## 6.3 Training

We selected 400,000 random records from the training indices.

The model was trained using:

```python
model.fit(X_train, y_train)
```

Observed training time:

**Approximately 52.74 seconds.**

This is the result from our development machine and may vary on another system.

## 6.4 Model saving

After training, we saved two files:

```python
import joblib

joblib.dump(
    model,
    "nids_random_forest.pkl"
)

joblib.dump(
    feature_names,
    "feature_names.pkl"
)
```

Files saved in:

`Network Intrusion Detection System\Model\`

The model file is approximately 15.6 MB.

The feature list stores the exact 70 feature names and their order.

These files allow the Streamlit application to load the trained model without training it again.

---

# 7. Model Evaluation

We evaluated the trained model on the 504,160-record test subset.

The confusion matrix was:

| Actual / Predicted | BENIGN | MALICIOUS |
|---|---:|---:|
| BENIGN | 418,649 | 363 |
| MALICIOUS | 259 | 84,889 |

For malicious traffic:

- True Positives (TP): 84,889
- False Positives (FP): 363
- False Negatives (FN): 259
- True Negatives (TN): 418,649

## 7.1 Evaluation metrics

| Metric | Result |
|---|---:|
| Accuracy | 99.88% |
| Precision | 99.57% |
| Recall | 99.70% |
| F1 Score | 99.64% |
| False Positive Rate | 0.0866% |
| False Negative Rate | 0.3042% |

### Accuracy

Measures the percentage of all test records classified correctly.

### Precision

Of all records predicted as malicious, how many were actually malicious?

### Recall

Of all actual malicious records, how many did the model detect?

### F1 Score

The harmonic mean of precision and recall.

### False Positive Rate

The proportion of benign records incorrectly classified as malicious.

### False Negative Rate

The proportion of malicious records incorrectly classified as benign.

## 7.2 Important evaluation limitation

The current evaluation uses a stratified random split of a deduplicated dataset.

Network flows from similar capture periods can still have related patterns across the training and testing subsets. Therefore, the 99.88% accuracy should be treated as an initial baseline, not proof of real-world performance.

A later improvement should evaluate on completely held-out capture days or sessions.

---

# 8. How Machine Learning Is Integrated into the Website

This is one of the most important parts of the project.

The model is trained separately in JupyterLab. We do not train the model every time the Streamlit application starts.

Instead, we save the trained model and load it inside the dashboard.

## 8.1 Model integration architecture

```text
CICIDS2017 Dataset
        |
        v
JupyterLab
        |
        v
Data Preprocessing
        |
        v
Feature Selection
        |
        v
Train Random Forest
        |
        v
Model Evaluation
        |
        v
Save Model (.pkl)
        |
        v
+--------------------------+
| Streamlit Dashboard      |
|                          |
| Upload CSV               |
|       |                  |
|       v                  |
| Validate 70 Features     |
|       |                  |
|       v                  |
| Load Trained Model       |
|       |                  |
|       v                  |
| Predict Traffic          |
|       |                  |
|       v                  |
| BENIGN / MALICIOUS       |
+--------------------------+
        |
        v
   MySQL Database
        |
        v
 Dashboard and Alerts
```

## 8.2 predictor.py

Location:

`Dashboard\predictor.py`

This file connects the trained model to the application.

At application startup, it loads:

- `nids_random_forest.pkl`
- `feature_names.pkl`

It defines the function:

```python
predict_traffic(data)
```

### What this function does

1. Receives an uploaded pandas DataFrame.
2. Copies the DataFrame.
3. Removes BOM characters and extra whitespace from column names.
4. Checks whether all 70 required model features exist.
5. Selects features in the saved model order.
6. Converts feature values to numeric values.
7. Replaces positive and negative infinity with missing values.
8. Identifies rows with missing or invalid feature values.
9. Skips invalid rows.
10. Runs model predictions on valid rows.
11. Obtains prediction probabilities.
12. Calculates confidence as the highest predicted class probability.
13. Returns a DataFrame containing predictions and confidence scores.

The returned result has two columns:

| Column | Meaning |
|---|---|
| prediction | BENIGN or MALICIOUS |
| confidence | Highest predicted class probability |

The original DataFrame indices are preserved for valid rows so that predictions can be matched with their original traffic records.

### Important distinction

The prediction confidence is not the same as guaranteed correctness.

It represents the model's estimated probability for its predicted class.

---

# 9. Streamlit Website Architecture

## 9.1 Why Streamlit?

We selected Streamlit because:

- It allows Python-based web application development.
- It works directly with pandas DataFrames.
- It supports interactive filters and file uploads.
- It integrates with Plotly.
- It is suitable for building machine learning dashboards quickly.

We did not build a separate React frontend or Node.js backend.

The application is implemented using Python and Streamlit.

## 9.2 Application entry point: app.py

Location:

`Dashboard\app.py`

This is the main application file.

It performs the following tasks:

1. Configures the Streamlit page.
2. Loads the shared CSS styling.
3. Connects to the database through the imported SQLAlchemy engine.
4. Retrieves traffic records from MySQL.
5. Retrieves security alerts from MySQL.
6. Calculates dashboard statistics.
7. Displays the sidebar navigation.
8. Calls the corresponding page-rendering function.

The application uses a custom sidebar with five pages:

- Dashboard
- Live Monitoring
- Traffic Analysis
- Security Alerts
- Model Performance

### Page routing

The application uses conditional statements:

```python
if page == "Dashboard":
    render_dashboard(...)

elif page == "Live Monitoring":
    render_live_monitoring(...)

elif page == "Traffic Analysis":
    render_traffic_analysis(...)

elif page == "Security Alerts":
    render_security_alerts(...)

elif page == "Model Performance":
    render_model_performance()
```

This keeps each page's code separate and makes the application easier to maintain.

## 9.3 Individual page files

### dashboard.py

Location:

`Dashboard\views\dashboard.py`

Purpose:

- Display total network flows.
- Display malicious traffic count.
- Display benign traffic count.
- Calculate threat percentage.
- Display traffic classification charts.
- Display attack distribution.
- Show recent security alerts.

### live_monitoring.py

Location:

`Dashboard\views\live_monitoring.py`

Purpose:

- Upload a CICIDS2017 CSV file.
- Run predictions using `predict_traffic()`.
- Display classified, benign and malicious flow counts.
- Display average prediction confidence.
- Display invalid rows skipped.
- Show a prediction distribution chart.
- Display prediction records.
- Download prediction results.
- Save predictions and security alerts to MySQL.

It uses Streamlit session state to retain prediction results during reruns.

Important session-state keys:

- `nids_uploaded_data`
- `nids_results`
- `nids_saved`

The page also shows previously recorded database activity.

**Current limitation:** It does not automatically capture live network packets.

### traffic_analysis.py

Location:

`Dashboard\views\traffic_analysis.py`

Purpose:

- Read traffic records from the database.
- Filter by BENIGN or MALICIOUS.
- Filter by protocol.
- Filter by destination port.
- Search source and destination IP addresses.
- Display filtered traffic metrics.
- Display a traffic records table.
- Export filtered results to CSV.

### security_alerts.py

Location:

`Dashboard\views\security_alerts.py`

Purpose:

- Display total security alerts.
- Display critical, high and medium severity counts.
- Filter alerts by severity.
- Filter alerts by attack type.
- Search alert descriptions.
- Display incident records.
- Export filtered alerts to CSV.

### model_performance.py

Location:

`Dashboard\views\model_performance.py`

Purpose:

- Display dataset information.
- Display model training and testing sample counts.
- Display accuracy, precision, recall and F1 score.
- Display the confusion matrix.
- Display false positive and false negative rates.

The current evaluation values are hardcoded in this page from the previously completed evaluation. They are not dynamically loaded from a metrics artifact.

---

# 10. Database Design and MySQL Integration

## 10.1 Database selection

We selected MySQL for storing network traffic and security alerts.

Database name:

`nids_db`

MySQL connection configuration:

| Setting | Value |
|---|---|
| Host | 127.0.0.1 |
| Port | 3306 |
| Username | root |
| Database | nids_db |
| Connection name in Workbench | NIDS Local |

The database password is configured locally in the Python application. It should not be included in public documentation or committed to GitHub.

## 10.2 Database schema

We created two main tables.

### Table 1: traffic_logs

This table stores network traffic records and their model predictions.

| Column | Data type | Description |
|---|---|---|
| id | INT, AUTO_INCREMENT, PK | Unique record ID |
| timestamp | DATETIME | Record timestamp |
| source_ip | VARCHAR(45) | Source IP address |
| destination_ip | VARCHAR(45) | Destination IP address |
| source_port | INT | Source port |
| destination_port | INT | Destination port |
| protocol | VARCHAR(20) | Network protocol |
| flow_duration | DOUBLE | Flow duration |
| prediction | VARCHAR(50) | BENIGN or MALICIOUS |
| confidence | FLOAT | Prediction confidence |

### Table 2: security_alerts

This table stores security incidents generated from malicious predictions.

| Column | Data type | Description |
|---|---|---|
| id | INT, AUTO_INCREMENT, PK | Unique alert ID |
| timestamp | DATETIME | Alert timestamp |
| source_ip | VARCHAR(45) | Source IP address |
| destination_ip | VARCHAR(45) | Destination IP address |
| attack_type | VARCHAR(50) | Alert classification |
| severity | VARCHAR(20) | Alert severity |
| description | TEXT | Alert description |

Both tables allow nullable fields.

### Why two tables?

We separated traffic records and security alerts because they serve different purposes.

`traffic_logs` stores all classified traffic, including benign records.

`security_alerts` stores malicious incidents that need investigation.

This avoids mixing ordinary network traffic with security incidents.

## 10.3 Database connection: database.py

Location:

`Dashboard\database.py`

We use SQLAlchemy with the PyMySQL driver.

The connection URL follows this structure:

```python
mysql+pymysql://USERNAME:PASSWORD@HOST:PORT/DATABASE
```

We also use:

```python
from urllib.parse import quote_plus
```

This safely encodes special characters in the password.

The SQLAlchemy engine is created using:

```python
engine = create_engine(DATABASE_URL)
```

The engine is imported by the main application and other database-related modules.

A `test_connection()` function is also available to check the database connection.

## 10.4 How the website connects to MySQL

The main application imports the engine:

```python
from database import engine
```

It retrieves database records using SQL queries through SQLAlchemy.

Conceptually:

```sql
SELECT *
FROM traffic_logs
ORDER BY timestamp DESC;
```

And:

```sql
SELECT *
FROM security_alerts
ORDER BY timestamp DESC;
```

The application uses `pd.read_sql()` to load query results into pandas DataFrames.

The database loader is cached for five seconds:

```python
@st.cache_data(ttl=5)
def load_data(query):
    with engine.connect() as connection:
        return pd.read_sql(text(query), connection)
```

A refresh button clears the cache and reloads the data.

## 10.5 How predictions are saved

The `live_monitoring.py` module uses a `save_predictions()` helper.

The process is:

1. Receive uploaded network traffic data.
2. Receive the corresponding model predictions.
3. Prepare the traffic records.
4. Insert traffic information into `traffic_logs`.
5. Identify malicious predictions.
6. Prepare corresponding alert records.
7. Insert the alerts into `security_alerts`.

The current schema does not store all 70 model features in MySQL. It stores selected summary fields, predictions and confidence.

The uploaded prediction CSV can be downloaded separately with the complete input feature data and prediction results.

### Current database activity

At the last verified stage, the database contained approximately:

| Record type | Count |
|---|---:|
| Traffic records | 170,237 |
| Security alerts | 2,119 |
| Detected threats | 2,119 |

The traffic table includes 168,118 benign records and 2,119 records classified as malicious.

Some source and destination IP fields are NULL because the currently stored flow records do not provide those values through the existing save implementation.

**Do not rerun the seed script or save the same uploaded CSV again without checking for duplicates.** The existing database already contains the original records.

---

# 11. Styling and UI Components

## 11.1 Shared styling: style.py

Location:

`Dashboard\config\style.py`

We use a `load_css()` function to apply shared CSS to the Streamlit application.

The styling includes:

- Inter font.
- Theme-aware background and text colors.
- Sidebar background and borders.
- Consistent page spacing.
- Metric card design.
- Rounded borders.
- Table styling.
- Button styling.
- Input field styling.
- Responsive adjustments.

The CSS is loaded once from `app.py`.

## 11.2 Reusable components

### metrics.py

Contains reusable metric-card functionality.

### charts.py

Contains reusable Plotly chart functions.

This prevents repeating chart code across different pages.

---

# 12. Current Application Workflow

The following describes how the current prototype operates.

```text
                USER
                  |
                  v
        Streamlit Web Dashboard
                  |
                  v
          Live Monitoring Page
                  |
                  v
          Upload CICIDS2017 CSV
                  |
                  v
          Read CSV with pandas
                  |
                  v
          Validate Required Features
                  |
                  v
       Select the 70 Model Features
                  |
                  v
          Clean Invalid Values
                  |
                  v
       Load Trained Random Forest
                  |
                  v
            Make Predictions
                  |
          +-------+-------+
          |               |
          v               v
        BENIGN         MALICIOUS
          |               |
          +-------+-------+
                  |
                  v
       Calculate Prediction Confidence
                  |
                  v
          Display Results in UI
                  |
          +-------+-------+
          |               |
          v               v
     Download CSV     Save to MySQL
                          |
                 +--------+--------+
                 |                 |
                 v                 v
            traffic_logs      security_alerts
                 |                 |
                 +--------+--------+
                          |
                          v
                Dashboard / Reports
```

---

# 13. Running the Project

## 13.1 Conda environment

The application uses a dedicated Conda environment.

Environment location:

`C:\Users\shivansh bisht\.conda\envs\NIDS`

Python version:

`3.11.17`

## 13.2 Open the Dashboard directory

Open PowerShell or the VS Code terminal.

Navigate to:

```powershell
cd "C:\Users\shivansh bisht\Downloads\Network Intrusion Detection System\Dashboard"
```

## 13.3 Activate the environment

```powershell
conda activate "C:\Users\shivansh bisht\.conda\envs\NIDS"
```

## 13.4 Start Streamlit

```powershell
python -m streamlit run app.py
```

Streamlit will start a local web server and provide a local URL, usually:

`http://localhost:8501`

Open the URL in a browser.

## 13.5 Prerequisites

Before running the application:

1. MySQL Server must be running.
2. The `nids_db` database must exist.
3. Both database tables must exist.
4. Database connection settings must be correct.
5. The trained model files must exist in the `Model` directory.
6. The NIDS Conda environment must be activated.

---

# 14. Current Project Status

## 14.1 Completed work

| Component | Status |
|---|---|
| CICIDS2017 dataset loading | Completed |
| Dataset cleaning | Completed |
| Missing and infinite value handling | Completed |
| Duplicate removal | Completed |
| Label correction | Completed |
| Binary classification target | Completed |
| Constant feature removal | Completed |
| Train/test splitting | Completed |
| Random Forest training | Completed |
| Model evaluation | Completed |
| Model serialization | Completed |
| Feature list serialization | Completed |
| MySQL database creation | Completed |
| Traffic table creation | Completed |
| Security alerts table creation | Completed |
| SQLAlchemy connection | Completed |
| Streamlit application | Completed |
| Custom sidebar navigation | Completed |
| Dashboard page | Completed |
| CSV prediction page | Completed |
| Traffic analysis page | Completed |
| Security alerts page | Completed |
| Model performance page | Completed |
| CSS styling | Completed |
| CSV prediction export | Completed |
| Database storage of predictions | Completed |
| Initial end-to-end testing | Completed |

## 14.2 Current limitations

These limitations must be understood before claiming that the system is fully real-time.

### 1. No automatic live packet capture

The application currently accepts CSV files.

It does not continuously monitor a network interface.

### 2. Binary classification only

The trained model predicts:

- BENIGN
- MALICIOUS

It does not currently identify the exact attack category.

### 3. IP addresses are not currently populated

The current saved records contain NULL source and destination IP values where the input-to-database mapping does not provide them.

### 4. Database stores selected fields only

The 70 model features are not all stored in the traffic table.

### 5. Model metrics are hardcoded

The Model Performance page currently displays previously calculated evaluation results rather than loading a saved evaluation artifact.

### 6. Model generalization needs additional testing

A separate held-out capture-day evaluation is still needed.

### 7. CICFlowMeter integration is incomplete

The tool has been installed and opened, but it is not connected to the Streamlit application for automatic live extraction.

---

# 15. Remaining Work and Future Development

The following is the recommended continuation plan. These tasks have not all been implemented yet.

## Phase 1: Stabilize the current prototype

Priority: High

- Back up the complete project folder.
- Verify that all five pages still work.
- Verify MySQL connectivity.
- Check that model files load correctly.
- Test CSV uploads with valid and invalid files.
- Check for duplicate database inserts.
- Move database credentials into environment variables.
- Verify the actual installed package versions and update `requirements.txt`.

## Phase 2: Improve ML evaluation

Priority: High

- Perform evaluation on held-out capture days or sessions.
- Compare performance across different attack categories.
- Generate classification reports.
- Save metrics to a JSON file or another model artifact.
- Make the Model Performance page load the saved evaluation results.
- Examine false positives and false negatives.

Do not immediately change the current trained model until the evaluation is understood.

## Phase 3: Improve database design

Priority: Medium

Potential improvements:

- Add a batch or upload identifier to traffic records.
- Add indexes for timestamp, prediction and alert severity.
- Add a mechanism to avoid duplicate inserts.
- Store additional network metadata when available.
- Store the full flow feature data in a separate table only if required.
- Use environment variables for database credentials.

## Phase 4: CICFlowMeter integration

Priority: High for live monitoring

The planned workflow is:

```text
Network Interface / PCAP
          |
          v
      CICFlowMeter
          |
          v
    Extract Flow Features
          |
          v
    Validate 70 Features
          |
          v
    Random Forest Model
          |
          v
    BENIGN / MALICIOUS
          |
          v
       MySQL
          |
          v
   Streamlit Dashboard
```

Before implementing this:

- Verify feature names.
- Verify feature order.
- Verify feature units and definitions.
- Compare generated flow records with the model's training input.
- Test prediction on a small sample.
- Only then connect the extraction process to the dashboard.

CICFlowMeter-generated records must not be assumed compatible merely because they have similar column names.

## Phase 5: Multiclass classification

Priority: Medium

The current model is binary.

A future version could identify specific classes such as:

- BENIGN
- DDoS
- PortScan
- Bot
- Web Attack categories
- Other attack categories represented in the dataset

This requires a separate multiclass training and evaluation workflow.

It should not be confused with the existing binary model.

## Phase 6: Real-time dashboard improvements

Priority: Medium

Once live traffic capture is connected:

- Automatic refresh.
- Live traffic counters.
- Recent detection updates.
- Alert notifications.
- Better source/destination IP display.
- Time-based traffic charts.
- Detection history.

## Phase 7: Final deployment and documentation

- Prepare a complete architecture diagram.
- Prepare a database ER diagram.
- Prepare a model workflow diagram.
- Document installation and setup.
- Prepare project report and presentation.
- Prepare demonstration data.
- Test on another Windows machine.
- Consider deployment options if required by the project.

---

# 16. Important Development Decisions

These decisions should be preserved when continuing with another AI agent.

1. We selected MySQL instead of SQLite or MongoDB.
2. The dashboard is implemented entirely using Streamlit and Python.
3. We use custom navigation in `app.py`.
4. We use a folder named `views`, not `pages`, to avoid Streamlit's automatic multipage discovery.
5. Model training is separate from the dashboard.
6. We load the serialized Random Forest model from the `Model` folder.
7. We save the model's ordered feature list separately.
8. The current model is binary, not multiclass.
9. The current application supports CSV-based analysis, not automatic live capture.
10. The existing database contains traffic and alert records. Avoid unnecessary reseeding or duplicate uploads.
11. The current UI is already functional and visually polished. Avoid redesigning working pages without a specific reason.
12. Prefer incremental modifications instead of rewriting the complete application.

---

# 17. Instructions for the Next AI Agent

When continuing this project, follow these instructions.

## First: Understand the existing implementation

Read the existing project files before suggesting code changes.

Important files to inspect:

1. `Dashboard/app.py`
2. `Dashboard/database.py`
3. `Dashboard/predictor.py`
4. `Dashboard/views/live_monitoring.py`
5. `Dashboard/views/dashboard.py`
6. `Dashboard/views/traffic_analysis.py`
7. `Dashboard/views/security_alerts.py`
8. `Dashboard/views/model_performance.py`
9. `Dashboard/components/metrics.py`
10. `Dashboard/components/charts.py`
11. `Dashboard/config/style.py`

## Second: Preserve working functionality

Do not:

- Rebuild the dashboard from scratch.
- Replace MySQL with another database without a reason.
- Retrain the model unnecessarily.
- Delete existing database records.
- Rerun seed scripts without checking existing records.
- Assume live packet capture already works.
- Claim multiclass prediction is implemented.
- Change the 70-feature order without updating the model and feature artifact together.

## Third: Follow the user's preferred working style

- Explain one step at a time.
- Give exact file paths.
- Clearly state whether code should be pasted into VS Code, JupyterLab or PowerShell.
- Provide complete replacement code only when necessary.
- Explain what a change does before asking the user to make it.
- Do not introduce unnecessary complexity.
- Verify each change before moving to the next.

## Fourth: Verify before implementing new functionality

When a task depends on existing code, inspect the relevant file first.

Do not assume that a function, database column or feature exists without checking.

If a schema change is required, explain its impact on existing data before modifying it.

## Fifth: Maintain technical accuracy

Clearly distinguish between:

- Completed functionality.
- Partially implemented functionality.
- Planned functionality.

In particular, automatic live packet capture is still pending.

---

# 18. Final Summary

We have developed a working prototype of a Machine Learning-Based Network Intrusion Detection System.

The project uses CICIDS2017 as the training dataset, pandas and NumPy for preprocessing, scikit-learn for Random Forest training, joblib for model serialization, Streamlit for the dashboard, SQLAlchemy and PyMySQL for database connectivity, and MySQL for persistent storage.

The model is trained separately and integrated into the dashboard through a prediction module.

The application supports CSV upload, binary traffic classification, confidence calculation, traffic analysis, security alerts, MySQL storage, and model evaluation visualization.

The next major technical milestone is to establish reliable feature compatibility with CICFlowMeter and integrate actual network traffic capture.

**Current project stage: Functional CSV-based NIDS prototype.**

**Next major milestone: Validated live network flow extraction and model integration.**
