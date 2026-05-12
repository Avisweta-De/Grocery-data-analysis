# 🛒 Grocery Data Analysis with Cloud Pipeline

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)](https://streamlit.io/)

> A comprehensive cloud-based data analysis platform for mining frequent itemsets and generating association rules from grocery store transaction data.

## � Live Demo

🚀 **[Try the Interactive Dashboard](https://grocery-data-analysis.streamlit.app/)** - Explore the Streamlit app hosted on Streamlit Cloud!

---

## �🎯 Overview

This project demonstrates end-to-end data pipeline architecture integrating multiple cloud platforms (GCP, Azure Databricks, Delta Lake) with advanced analytics algorithms. It performs frequent itemset mining using **Apriori** and **FP-Growth** algorithms to uncover customer purchasing patterns.

**Key Capabilities:**
- Frequent itemset mining from transaction data
- Association rule generation and analysis
- Cloud-native ETL pipeline
- Interactive web-based dashboard
- Production-ready deployment

---

## 📊 Features

✅ **Dual Algorithm Support**
- Apriori algorithm implementation
- FP-Growth algorithm implementation
- Comparative performance analysis

✅ **Data Processing**
- ETL pipeline for data transformation
- Support for large-scale transaction datasets
- Efficient data filtering and preprocessing

✅ **Interactive Visualization**
- Real-time Plotly charts
- Streamlit web interface
- Multiple analysis perspectives

✅ **Cloud Infrastructure**
- Google Cloud Platform integration
- Azure Databricks support
- Delta Lake data lakehouse
- Render Cloud deployment

---

## 🏗️ Architecture

![Cloud Data Pipeline Architecture](./main.png)

### **Data Pipeline Components**

#### **1. Data Ingestion**
- Local transaction data → Google Cloud Storage (GCS)
- Structured data in GCP SQL Server
- JDBC extraction to Azure

#### **2. Google Cloud Platform**
- **GCS Buckets**: Raw and staging data storage
- **SQL Server**: Transaction data repository
- **JDBC**: Seamless data connection

#### **3. Azure Databricks**
- **Notebooks**: ETL transformation logic
- **Delta Lake**: Optimized data lakehouse
- **Clusters**: Scalable compute resources

#### **4. Analytics & Visualization**
- **Streamlit App**: Web-based dashboard
- **Plotly**: Interactive visualizations
- **Python**: Data analysis algorithms

#### **5. Deployment**
- **GitHub**: Version control & collaboration
- **Render**: Production hosting

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager
- Git

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/Avisweta-De/Grocery-Data-Analysis.git
cd Grocery-Data-Analysis

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
streamlit run app.py
```

Visit `http://localhost:8501` to access the dashboard.

---

## 📁 Project Structure

```
├── app.py                                      # Streamlit web application
├── ETL for Grocery Store Transactions.py      # ETL pipeline
├── Grocery Data Analysis and Association Rules.py  # Analysis algorithms
├── requirements.txt                            # Python dependencies
├── Data/
│   ├── Apriori_rules.csv                      # Apriori algorithm results
│   └── FP_rules.csv                           # FP-Growth algorithm results
├── Plots/                                      # Generated visualizations
└── Reports and Other Files/
    ├── DataStaging.ipynb                      # Data staging notebook
    ├── Groceries_dataset.csv                  # Raw transaction data
    └── transactions.csv                       # Processed transactions
```

---

## 📚 Usage

### Running the Web Application
```bash
streamlit run app.py
```

### Exploring Data
- Navigate to "Algorithm Findings" to see association rules
- Use "Plots and Analysis" for visualizations
- Filter by support, confidence, and lift thresholds

### ETL Pipeline
```bash
python "ETL for Grocery Store Transactions.py"
```

### Data Analysis
```bash
python "Grocery Data Analysis and Association Rules.py"
```

---

## 🔍 Algorithms Implemented

### **Apriori Algorithm**
- Generates frequent itemsets iteratively
- Calculates support and confidence metrics
- Effective for sparse datasets

### **FP-Growth Algorithm**
- Uses frequent pattern tree structure
- More efficient than Apriori
- Better performance on large datasets

---

## 📊 Key Metrics

- **Support**: Percentage of transactions containing itemset
- **Confidence**: Probability of consequent given antecedent
- **Lift**: How much more likely items are bought together
- **Leverage**: Difference between actual and expected frequency

---

## ☁️ Cloud Deployment

### Deploy to Render
1. Push code to GitHub repository
2. Create new Web Service on Render
3. Connect GitHub account
4. Select this repository
5. Build command: `pip install -r requirements.txt`
6. Start command: `streamlit run app.py`

### Azure Databricks Setup
See [SETUP.md](SETUP.md) for detailed cloud configuration instructions.

---

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

**Quick steps:**
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

---

## 📞 Support

- 📖 **Documentation**: See [SETUP.md](SETUP.md) for detailed setup instructions
- 🐛 **Issues**: [GitHub Issues](https://github.com/Avisweta-De/Grocery-Data-Analysis/issues)
- 💬 **Questions**: Open a discussion on GitHub

---

## 🔄 Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history and updates.

---

## ⭐ Acknowledgments

- Original project framework and concepts
- Community contributions and feedback
- Cloud platform documentation and resources

---

**Made with ❤️ for data enthusiasts and cloud engineers**

---

### **6. Render Cloud**
- Final analysis and deployments are pushed to the Render Cloud, enabling integration with end-user applications and services.

---

## **Workflow**

1. **Data Ingestion**: Raw data is uploaded from the local system to GCP buckets.
2. **Data Storage**: Data is structured and stored in an SQL Server on GCP.
3. **Data Extraction**: Using JDBC, the data is extracted from the SQL Server to the Databricks Workspace.
4. **Data Transformation**: Transformation and data wrangling are conducted in Databricks Notebooks.
5. **Data Storage in Delta Lake**: Transformed data is stored in Delta Lake, enabling a lakehouse architecture.
6. **Analytics and Deployment**: The processed data is analyzed, and results are deployed for further use.
7. **Version Control**: All code and notebooks are maintained in GitHub.
8. **App Creation** : A streamlit app is created.
9. **Final Deployment**: App is deployed to the Render Cloud for accessibility and integration.

---

## **Technologies Used**

- **Google Cloud Platform**: Data storage and SQL server hosting.
- **Azure Databricks**: Data processing and transformation.
- **Delta Lake**: Efficient storage and querying.
- **GitHub**: Version control for development and collaboration.
- **Render Cloud**: Final deployment for application integration.
- **Backend and Frontend**: Streamlit


## Getting Started

### Prerequisites
- Python 3.11 used
- Setup of Pipeline as per architecture

### Installation
1. **Clone the repository**:
   ```bash
   git clone https://github.com/Avisweta-De/Grocery-Data-Analysis.git
   cd Grocery-Data-Analysis
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

5. **Access the Application**:
   Open your browser and navigate to `http://localhost:5000`.

## Usage
- **Algorithm Findings**: To find the association rules given the minimum values of support, confidence and lift.
- **Plots and Analysis**: Some important plots related to data.


---
