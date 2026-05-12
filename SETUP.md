# Setup Instructions

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git

## Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Avisweta-De/Grocery-Data-Analysis.git
cd grocery-data-analysis-cloud-pipeline
```

### 2. Create Virtual Environment

```bash
# For Windows
python -m venv venv
venv\Scripts\activate

# For macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare Data

Ensure the following directory structure exists:
```
project_root/
├── Data/
│   ├── Apriori_rules.csv
│   └── FP_rules.csv
├── Plots/
└── Reports and Other Files/
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will be available at `http://localhost:8501`

## Cloud Deployment

### Google Cloud Platform (GCP)
1. Create a GCP project
2. Set up Cloud Storage buckets
3. Deploy SQL Server instance
4. Configure JDBC connections

### Azure Databricks
1. Create Databricks workspace
2. Upload notebooks for ETL
3. Configure Delta Lake
4. Set up cluster configurations

### Render Cloud (Streamlit)
1. Push code to GitHub
2. Create new service on Render
3. Connect GitHub repository
4. Deploy Streamlit application

## Troubleshooting

### Issue: Module not found
**Solution:** Ensure all dependencies are installed with `pip install -r requirements.txt`

### Issue: Data files not found
**Solution:** Verify the `Data/` directory exists and contains required CSV files

### Issue: Port 8501 already in use
**Solution:** Run on different port with `streamlit run app.py --server.port 8502`

## Need Help?

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines or open an issue on GitHub.
