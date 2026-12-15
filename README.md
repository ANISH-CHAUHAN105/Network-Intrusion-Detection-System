# Network Intrusion Detection System (NIDS)

A machine-learning-based Network Intrusion Detection System that analyzes network traffic and helps identify potentially malicious activities. The project uses the **CICIDS2017 dataset**, network-flow features generated using **CICFlowMeter**, and a **Random Forest** classifier. A **Streamlit** web dashboard provides an interface for viewing traffic analysis, security alerts, and model performance.

## Features

- **Machine Learning:** Uses a Random Forest classifier for network traffic classification.
- **Network Flow Analysis:** Works with CICIDS2017-compatible network-flow features.
- **Interactive Dashboard:** Streamlit interface with dashboard metrics, traffic analysis, security alerts, live monitoring interface, and model performance sections.
- **MySQL Integration:** Stores and retrieves traffic information and security-related data.
- **CSV Analysis:** Supports processing network-flow data from CSV files.
- **Visualization:** Displays network traffic statistics and analysis through interactive charts.
- **Demo Data:** Includes a utility for inserting demonstration data into the database.

> **Current limitation:** Automatic live packet capture and integration with the ML prediction pipeline are not yet implemented. The current application supports CSV-based traffic analysis and dashboard functionality. Live monitoring is planned for a future development stage.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend and ML processing |
| Streamlit | Web dashboard |
| Pandas | Data processing |
| Scikit-learn | Machine learning |
| Random Forest | Traffic classification |
| CICIDS2017 | Network intrusion detection dataset |
| CICFlowMeter | Network-flow feature extraction |
| MySQL | Database |
| SQLAlchemy | Database connectivity |
| Plotly | Data visualization |

## Project Structure

```text
Network-Intrusion-Detection-System/
│
├── Dashboard/
│   ├── app.py
│   ├── database.py
│   ├── predictor.py
│   ├── requirements.txt
│   ├── seed_demo_data.py
│   │
│   ├── components/
│   ├── config/
│   └── views/
│
├── Model/
│   ├── feature_names.pkl
│   └── nids_random_forest.pkl
│
├── .gitignore
└── README.md
```

The CICIDS2017 dataset, original PCAP files, and generated flow CSV files are not included in this repository. Obtain the dataset separately from its official source.

## Getting Started

The following instructions explain how to set up and run the project on a Windows computer.

### Prerequisites

Install the following software:

- Python 3.11
- MySQL Server
- Git
- Anaconda or Miniconda (recommended)

For the current CSV-analysis version, CICFlowMeter and Npcap are not required to run the Streamlit dashboard.

### 1. Clone the Repository

Open PowerShell or Command Prompt and execute:

```bash
git clone https://github.com/ANISH-CHAUHAN105/Network-Intrusion-Detection-System.git
```

Navigate to the project directory:

```bash
cd Network-Intrusion-Detection-System
```

### 2. Create a Python Environment

Using Conda:

```bash
conda create -n nids python=3.11
```

Activate the environment:

```bash
conda activate nids
```

### 3. Install Dependencies

Navigate to the Dashboard directory:

```bash
cd Dashboard
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Make sure MySQL Server is installed and running.

Open MySQL and create the project database:

```sql
CREATE DATABASE nids_db;
```

Configure the database connection using your local MySQL credentials.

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

Create your local environment file from the example:

**PowerShell:**
```powershell
Copy-Item .env.example .env
```

Open `.env` in a text editor and replace `your_mysql_password` with your own MySQL password. Keep this file private; it is excluded from Git.

The application reads the settings from `.env`. The example values assume a local MySQL server and database named `nids_db`.

When you start the Streamlit application, it automatically creates the `traffic_logs` and `security_alerts` tables if they do not already exist. Existing records are not erased. You can also initialize them manually from the Dashboard directory with:

```bash
python database.py
```

**Important:** Create the `nids_db` database in MySQL before running the initialization command. Never commit your real `.env` file or database password to GitHub.

### 5. Run the Dashboard

From inside the `Dashboard` directory, execute:

```bash
streamlit run app.py
```

Streamlit will start the application and display a local URL, usually:

```text
http://localhost:8501
```

Open this URL in your browser to access the NIDS dashboard.

## Machine Learning Model

The project uses a Random Forest classifier for network-flow-based intrusion detection.

The `Model/` directory is intended to contain the trained model and its corresponding feature configuration.

```text
Model/
├── feature_names.pkl
└── nids_random_forest.pkl
```

The model requires compatible input features and preprocessing to generate predictions.

The feature names, ordering, and preprocessing applied to incoming data must match the requirements of the trained model.

## Dataset

This project uses the **CICIDS2017** dataset, which contains labelled network traffic representing benign activities and various attack scenarios.

Dataset source:

[Canadian Institute for Cybersecurity – CICIDS2017](https://www.unb.ca/cic/datasets/ids-2017.html)

The dataset is not included in this repository.

CICFlowMeter can be used to extract network-flow features from the dataset's PCAP files. The extracted features must be compatible with the model's expected input format.

## Running the Project on Another Computer

To run the project on another Windows computer:

1. Clone the GitHub repository.
2. Install Python 3.11 and MySQL Server.
3. Create and activate the Conda environment.
4. Install dependencies using `requirements.txt`.
5. Create the `nids_db` database in MySQL.
6. Configure the local database credentials.
7. Run the Streamlit application.

The trained model and other required project files must be available in the repository or downloaded separately.

Each computer requires its own local MySQL setup unless a shared database server is configured.

No separate server or internet connection is required to run the application after the required software, dependencies, and project files have been installed. Internet access is required for the initial downloads.

## Future Development

The following features are planned for future development:

- [ ] Complete Random Forest model training and evaluation.
- [ ] Integrate ML predictions with the Streamlit application.
- [ ] Integrate CICFlowMeter for automatic live packet capture.
- [ ] Develop an automated flow-processing pipeline.
- [ ] Connect live traffic records to the ML prediction model.
- [ ] Store automatically generated predictions in MySQL.
- [ ] Implement automatic security alert generation.
- [ ] Add automatic dashboard updates for live monitoring.
- [ ] Test the complete capture-to-prediction-to-dashboard workflow.
- [ ] Improve portability with an automated Windows setup and startup script.

## Security

- Keep database credentials private.
- Use environment variables or local configuration files for sensitive settings.
- Do not upload private packet captures or sensitive network information.
- Do not commit passwords, API keys, or other secret configuration files.

## Disclaimer

This project is developed for academic and educational purposes. Its predictions are intended to assist in identifying potentially malicious network traffic and should not be considered a replacement for a complete production-grade network security solution.