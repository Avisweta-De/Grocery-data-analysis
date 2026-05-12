# 📋 Quick Reference Card

## Project Overview

**Name:** Grocery Data Analysis with Cloud Pipeline  
**Type:** Data Science / Cloud Analytics  
**Status:** Production Ready ✅  
**License:** MIT  

---

## 🚀 Quick Start (5 minutes)

```bash
# 1. Clone repository
git clone https://github.com/Avisweta-De/Grocery-Data-Analysis.git
cd grocery-data-analysis-cloud-pipeline

# 2. Setup environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run application
streamlit run app.py

# 5. Open browser
# Navigate to http://localhost:8501
```

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| `app.py` | Streamlit web app - START HERE |
| `requirements.txt` | Python dependencies |
| `config.py` | Configuration module |
| `README.md` | Project documentation |
| `SETUP.md` | Installation guide |
| `.gitignore` | Git ignore rules |
| `Data/` | Precomputed analysis results |
| `Plots/` | Generated visualizations |

---

## 🔧 Common Commands

```bash
# Install packages
pip install -r requirements.txt

# Run application
streamlit run app.py

# Run with custom port
streamlit run app.py --server.port 8502

# Update dependencies
pip install --upgrade -r requirements.txt

# Check Python version
python --version

# Deactivate virtual environment
deactivate
```

---

## 📊 Application Sections

### Algorithm Findings
- **Apriori Algorithm**: Browse pre-computed association rules
- **FP-Growth Algorithm**: Compare with FP-Growth results
- **Filtering**: Apply support, confidence, lift thresholds
- **Export**: Download results as CSV

### Plots and Analysis
- **Customer Analysis**: Basket composition, top customers
- **Sales Trends**: Monthly/yearly sales patterns
- **Product Analysis**: Most purchased items, correlations
- **Interactive Charts**: Zoom, pan, download capabilities

---

## 🐍 Python Code Examples

### Load Data
```python
import pandas as pd
from config import APRIORI_RULES_FILE, FP_RULES_FILE

apriori_rules = pd.read_csv(APRIORI_RULES_FILE)
fp_rules = pd.read_csv(FP_RULES_FILE)
```

### Filter Rules
```python
# Filter by support
strong_rules = apriori_rules[apriori_rules['support'] > 0.01]

# Filter by confidence
confident_rules = strong_rules[strong_rules['confidence'] > 0.5]

# Filter by lift
lifted_rules = confident_rules[confident_rules['lift'] > 1.5]
```

### Create Visualization
```python
import plotly.express as px

fig = px.bar(apriori_rules.head(10), 
             x='itemsets', 
             y='support',
             title='Top 10 Itemsets by Support')
fig.show()
```

---

## 📈 Algorithms Explained

### Apriori
- **Best for**: Small to medium datasets
- **Speed**: Slower (generates all candidates)
- **Memory**: Higher memory usage
- **Output**: Complete results guaranteed

### FP-Growth
- **Best for**: Large datasets
- **Speed**: Faster (tree-based)
- **Memory**: Lower memory usage
- **Output**: Complete results with efficiency

---

## ☁️ Deployment

### Local Development
```bash
streamlit run app.py
```

### Cloud Deployment (Render)
1. Push code to GitHub
2. Connect GitHub to Render
3. Deploy as Web Service
4. Runtime: `streamlit run app.py`

### Docker (Optional)
```bash
docker build -t grocery-analysis .
docker run -p 8501:8501 grocery-analysis
```

---

## 🔗 Important Links

- **GitHub**: https://github.com/Avisweta-De/Grocery-Data-Analysis
- **Live App**: [Update with your deployment URL]
- **Documentation**: See README.md
- **Setup Guide**: See SETUP.md
- **Contribution Guide**: See CONTRIBUTING.md

---

## 📝 Git Workflow

```bash
# Create feature branch
git checkout -b feature/my-feature

# Make changes and commit
git add .
git commit -m "Add: description of changes"

# Push to GitHub
git push origin feature/my-feature

# Create pull request on GitHub
```

---

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| Module not found | Run `pip install -r requirements.txt` |
| Port 8501 in use | Use `--server.port 8502` |
| Data files missing | Check `Data/` directory exists |
| Git push fails | Run `git pull origin main` first |
| Slow application | Reduce dataset size or optimize queries |

---

## 📞 Need Help?

1. **Read**: Check README.md and SETUP.md
2. **Search**: Look through existing GitHub issues
3. **Ask**: Open a new GitHub issue with details
4. **Discuss**: Use GitHub Discussions for questions

---

## ✅ Pre-Upload Checklist

- [ ] `.gitignore` configured
- [ ] `requirements.txt` updated
- [ ] README.md personalized
- [ ] Local tests pass
- [ ] No sensitive data in commits
- [ ] Documentation complete
- [ ] License file present
- [ ] Git initialized and configured

---

## 📚 Key Metrics

| Metric | Meaning |
|--------|---------|
| **Support** | How often items appear together |
| **Confidence** | Probability of consequent given antecedent |
| **Lift** | How much more likely together than separate |
| **Leverage** | Actual vs expected frequency difference |

---

**Last Updated:** May 2026  
**Version:** 1.0.0
