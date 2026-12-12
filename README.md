# Network Intrusion Detection System (NIDS)

A machine-learning-based Network Intrusion Detection System that analyzes network-flow data and helps identify potentially malicious traffic. The project uses the **CICIDS2017 dataset**, flow features generated with **CICFlowMeter**, and a **Random Forest** classifier, with a **Streamlit** dashboard for viewing analysis and alerts.

## Features

- **Machine-learning detection:** Uses a trained Random Forest model to classify network flows.
- **Flow-based analysis:** Works with CICIDS2017-style flow features.
- **Interactive dashboard:** Streamlit interface for dashboard metrics, traffic analysis, security alerts, and model-performance information.
- **MySQL integration:** Stores and retrieves dashboard data through MySQL.
- **CSV analysis mode:** Supports analysis of flow data from CSV files.
- **Demo data utility:** Includes a script to seed demonstration data.

> **Note:** Live packet capture is not connected in the current version. The dashboard currently supports CSV analysis mode.

## Tech Stack

- Python
- Streamlit
- Pandas
- Scikit-learn
- Random Forest
- CICIDS2017
- CICFlowMeter
- MySQL
- SQLAlchemy
- Plotly

## Project Structure

```text
Network-Intrusion-Detection-System/
├── Dashboard/
│   ├── app.py
│   ├── database.py
│   ├── predictor.py
│   ├── requirements.txt
│   ├── seed_demo_data.py
│   ├── components/
│   ├── config/
│   └── views/
├── Model/
│   ├── feature_names.pkl
│   └── nids_random_forest.pkl
├── .gitignore
└── README.md
```

The CICIDS2017 dataset, PCAP files, and generated flow CSVs are not included in this repository. Obtain the dataset separately from its official source before performing dataset-based analysis.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ANISH-CHAUHAN105/Network-Intrusion-Detection-System.git
cd Network-Intrusion-Detection-System
```

### 2. Create and activate a Python environment

You can use Conda:

```bash
conda create -n nids python=3.11
conda activate nids
```

### 3. Install dependencies

```bash
cd Dashboard
pip install -r requirements.txt
```

### 4. Configure MySQL

Make sure MySQL Server is running and create the database:

```sql
CREATE DATABASE nids_db;
```

Set the database connection variables before starting the application.

**PowerShell:**

```powershell
$env:DB_USER="root"
$env:DB_PASSWORD="your_mysql_password"
$env:DB_HOST="127.0.0.1"
$env:DB_PORT="3306"
$env:DB_NAME="nids_db"
```

**Command Prompt:**

```cmd
set DB_USER=root
set DB_PASSWORD=your_mysql_password
set DB_HOST=127.0.0.1
set DB_PORT=3306
set DB_NAME=nids_db
```

You can use `Dashboard/.env.example` as a reference for the required variables. Do not commit your real password or other credentials.

### 5. Run the dashboard

From inside the `Dashboard` directory:

```bash
streamlit run app.py
```

Streamlit will display the local URL for opening the dashboard in your browser.

## Machine Learning Model

The repository includes the trained Random Forest model and its feature-name file in the `Model/` directory. The predictor loads these files to make predictions from compatible flow-feature data.

For reproducible predictions, input data must contain the same features and compatible preprocessing expected by the saved model.

## Dataset

This project uses the **CICIDS2017** intrusion-detection dataset. The dataset is not redistributed in this repository. Flow CSV files can be generated from PCAP data using CICFlowMeter, with feature names and formats compatible with the model.

## Security

- Keep database credentials private.
- Use your own local environment variables for database configuration.
- Do not upload datasets, packet captures, private traffic captures, or secret configuration files.

## Current Project Status

- Random Forest model: included
- Streamlit dashboard: included
- MySQL database integration: included
- CSV analysis mode: supported
- Live packet capture: not connected

## Disclaimer

This project is developed for academic and educational purposes. Model predictions are not a substitute for a complete production-grade network security solution.
<<<<<<< HEAD

=======
>>>>>>> adf3664a4acbb83c61cbd14aad7460eb045e2601
