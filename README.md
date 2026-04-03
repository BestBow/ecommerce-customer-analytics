# 📊 E-Commerce Customer Analytics (SQL + Python + Tableau)

## 🧠 Project Overview
This project analyzes an online retail dataset to extract meaningful business insights using SQL, Python, and Tableau. The goal is to understand customer behavior, revenue trends, and perform RFM-based customer segmentation — enhanced with K-Means clustering — to identify high-value and at-risk customers.

Dataset: [UCI Online Retail II – Kaggle](https://www.kaggle.com/datasets/mashlyn/online-retail-ii-uci)

---

## 🚀 Business Problem
E-commerce companies often struggle with:
- Identifying high-value customers
- Understanding customer churn risk
- Tracking revenue trends over time
- Improving marketing efficiency

This project addresses these challenges using data analytics, segmentation, and machine learning.

---

## 📦 Dataset
- **Source:** Kaggle – Online Retail II UCI Dataset
- **Period:** Transactions between 2009–2011
- **Fields:** InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country

---

## 🛠️ Tech Stack
| Tool | Purpose |
|---|---|
| SQL (SQLite) | Data cleaning, transformation, aggregation |
| Python (Pandas, Matplotlib) | Analysis & visualization |
| Scikit-learn | K-Means clustering |
| Tableau Public | Interactive dashboard |

---

## 📁 Project Structure
```
ecommerce-project/
│
├── data/
│   ├── online_retail_II.csv
│   ├── rfm_export.csv
│   ├── revenue_export.csv
│   └── country_export.csv
│
├── sql/
│   ├── schema.sql               # Table definitions
│   └── cleaning_queries.sql     # Cleaning, aggregation & RFM queries
│
├── python/
│   ├── create_db.py             # Creates SQLite database
│   ├── load_data.py             # Loads CSV into database
│   ├── rfm_analysis.py          # RFM analysis & visualizations
│   ├── kmeans_segmentation.py   # K-Means clustering on RFM data
│   └── export_for_tableau.py    # Exports CSVs for Tableau
│
├── outputs/
│   ├── cluster_distribution.png
│   ├── elbow_silhouette.png
│   ├── recency_vs_monetary.png
│   └── rfm_per_cluster.png
│
├── tableau/
│   └── dashboard.twbx
│
└── README.md
```

---

## 🧹 Data Processing Steps

### 1. Database Setup (SQL)
- Created SQLite database schema (`schema.sql`)
- Loaded raw CSV into `retail_raw` table

### 2. Data Cleaning (SQL)
- Removed null Customer IDs
- Filtered out cancelled invoices and negative quantities
- Created cleaned `retail_final` table with standardized column names

### 3. Feature Engineering (SQL)
| Metric | Definition |
|---|---|
| Monetary | Quantity × UnitPrice per customer |
| Frequency | Count of distinct invoices per customer |
| Recency | Days since last purchase |

### 4. RFM Segmentation (SQL + Python)
Rule-based segmentation as baseline:

| Segment | Criteria |
|---|---|
| 🟢 High Value | Recency < 30d, Frequency > 10, Monetary > $5,000 |
| 🔵 Loyal | Recency < 60d, Frequency > 5 |
| 🟡 Potential | Recency < 120d |
| 🔴 At Risk | All others |

### 5. K-Means Clustering (Python + Scikit-learn)
- Applied StandardScaler to normalize all 3 RFM features
- Used Elbow Method + Silhouette Score to determine optimal K
- Fit K-Means with K=4 clusters
- Mapped clusters to business segment labels based on RFM profiles

---

## 📊 Key Insights
- A small group of customers contributes a disproportionately large share of revenue
- Strong seasonality observed in Q4 (holiday effect)
- Revenue heavily concentrated in the United Kingdom
- K-Means clustering revealed distinct behavioral groups beyond rule-based thresholds

---

## 📈 Visualizations

### Python (outputs/)
- `elbow_silhouette.png` — Optimal K selection
- `cluster_distribution.png` — Customer count per segment
- `recency_vs_monetary.png` — Scatter plot of clusters
- `rfm_per_cluster.png` — Normalized RFM comparison per segment

### Tableau Dashboard
📌 [View Live Dashboard](#) ← replace with your Tableau Public URL

Includes:
- Customer segment breakdown
- Monthly revenue trend
- Revenue by country (map)

---

## ▶️ How to Run

```bash
# 1. Install dependencies
pip install pandas matplotlib scikit-learn

# 2. Set up database
python python/create_db.py

# 3. Load data
python python/load_data.py

# 4. Run RFM analysis
python python/rfm_analysis.py

# 5. Run K-Means clustering
python python/kmeans_segmentation.py

# 6. Export CSVs for Tableau
python python/export_for_tableau.py
```

---

## 🧠 Skills Demonstrated
- SQL data cleaning & aggregation
- RFM analysis & business segmentation
- Machine learning (K-Means clustering)
- Feature scaling & model evaluation (Elbow + Silhouette)
- Data visualization with Python & Tableau
- Analytical storytelling

---

## 📌 Future Improvements
- Customer Lifetime Value (CLV) modeling
- Churn prediction model
- Automated reporting pipeline

---

## 👨‍💻 Author
**Satvik Gahlot** — Data Analytics Portfolio Project