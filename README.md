# 📊 Synthetic Reality Lab — Retail Data Analytics

## Project Overview

Synthetic Reality Lab is a retail data analytics project designed to explore retail order activity, customer behavior, store performance, and promotion usage.

The project uses Python, Pandas, SQL, Plotly, and Streamlit to perform data understanding, data quality auditing, data cleaning, exploratory data analysis, SQL-based analysis, and interactive dashboard development.

The objective is to transform raw retail datasets into meaningful business insights through data analysis and visualization.

## 🎯 Project Objectives

- Understand the structure and quality of retail datasets.
- Identify missing values, duplicate records, and data consistency issues.
- Clean and preprocess datasets for analysis.
- Analyze order activity and monthly trends.
- Compare store performance using order counts.
- Explore customer activity and promotion usage.
- Build an interactive dashboard for data exploration.
- Communicate findings through visualizations and business insights.

## 🛠️ Technologies Used

- **Python** — Data analysis and application development
- **Pandas** — Data cleaning and manipulation
- **NumPy** — Numerical data operations where applicable
- **Matplotlib and Seaborn** — Exploratory visualization where used in the notebooks
- **SQL / SQLite** — Querying and analyzing structured data
- **Plotly** — Interactive charts
- **Streamlit** — Interactive dashboard development
- **Jupyter Notebook** — Analysis and documentation
- **Git and GitHub** — Version control and project hosting

## 📂 Dataset Overview

The project contains 12 retail datasets:

1. Categories
2. Customers
3. Employees
4. Order Items
5. Orders
6. Payments
7. Products
8. Promotions
9. Returns
10. Shipments
11. Stores
12. Suppliers

The orders dataset contains 300,000 rows and five columns:

- `order_id`
- `customer_id`
- `store_id`
- `order_date`
- `promotion_id`

The available order dates range from January 1, 2020, to January 1, 2024.

**Data limitation:** January 2024 contains only partial-month data, so it should not be directly compared with complete months without accounting for the difference.

## 🔄 Project Workflow

### 1. Data Understanding

- Inspected dataset structures and columns.
- Reviewed data types and dataset dimensions.
- Examined date ranges and identifier fields.

### 2. Data Quality Audit

- Checked missing values.
- Examined duplicate records.
- Reviewed identifier uniqueness.
- Checked primary-key candidates and referential integrity.
- Generated data quality reports.

### 3. Data Cleaning and Preprocessing

- Standardized column names.
- Processed datasets for downstream analysis.
- Saved processed CSV files separately from raw data.

### 4. Exploratory Data Analysis (EDA)

- Explored order activity over time.
- Examined store and customer activity.
- Investigated payment, return, shipment, and promotion datasets.
- Reviewed available numerical and date fields.

### 5. SQL Business Analysis

Used SQL queries to practice and perform structured analysis, including:

- Filtering and sorting records.
- Aggregating data using `GROUP BY`.
- Analyzing monthly order activity.
- Comparing store and customer activity.
- Exploring promotion usage.
- Joining related datasets where appropriate.

The SQL analysis notebook uses an in-memory SQLite database.

### 6. Interactive Dashboard

Developed an interactive retail analytics dashboard using Streamlit and Plotly.

Dashboard features include:

- KPI cards for total orders, unique customers, and stores with orders.
- Date-range filtering.
- Store selection.
- Monthly order trend visualization.
- Top 10 stores by order count.
- Promotion-associated order analysis.
- Automated descriptive business insights.
- Data quality summary and supporting dataset inventory.

## 📈 Key Findings

Based on the current dashboard results for the full dataset:

| Metric | Finding |
|---|---:|
| Total unique orders | 300,000 |
| Unique customers in orders | 49,886 |
| Stores with recorded orders | 100 |
| Highest-order month | July 2020 |
| Orders in July 2020 | 6,464 |
| Highest-order store | Store 7 |
| Orders associated with Store 7 | 3,167 |
| Average orders per represented month | Approximately 6,122 |

These figures describe order activity, not revenue or profit.

The average monthly order count includes January 2024, which is a partial month. Interpret the average with that limitation in mind.

## 💡 Business Insights

- July 2020 had the highest recorded monthly order count in the analyzed dataset.
- Store 7 had the highest recorded order count among stores.
- Monthly order trends help identify changes in order activity over time.
- Store-level analysis helps compare order volumes across locations.
- Promotion-associated order counts describe recorded usage but do not establish promotional effectiveness or causation.

## ⚙️ Installation and Setup

### Prerequisites

- Python installed on your system.
- The project repository downloaded or cloned locally.

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd synthetic-reality-lab
```

Replace the placeholder with your actual GitHub repository URL.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install pandas numpy matplotlib seaborn plotly streamlit jupyter
```

Install any additional packages required by your notebooks if applicable.

### 4. Run the dashboard

Make sure the processed CSV files are available in:

```text
data/processed/
```

Then run:

```bash
streamlit run dashboard.py
```

The Streamlit dashboard should open in your browser.

## 📁 Project Structure

```text
synthetic-reality-lab/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── data_understanding.ipynb
│   ├── 04_exploratory_data_analysis.ipynb
│   ├── 05_business_insights.ipynb
│   └── 06_sql_business_analysis.ipynb
│
├── reports/
│   ├── data quality reports
│   ├── EDA reports
│   └── business analysis reports
│
├── dashboard.py
├── requirements.txt
└── README.md
```

Update the notebook filenames and folder structure if your local project uses different names.

## ⚠️ Limitations

- The dashboard focuses on order activity and descriptive analysis.
- Order counts do not represent revenue, profit, or sales value.
- Promotion-associated orders alone cannot establish promotional effectiveness.
- January 2024 contains incomplete monthly data.
- Business findings depend on the available datasets and the selected filters.

## 🔮 Future Improvements

- Add verified sales and revenue KPIs if suitable monetary fields are available.
- Improve customer segmentation and customer activity analysis.
- Add richer date and category filters.
- Add additional cross-dataset analysis.
- Deploy the dashboard online.
- Add automated data validation and testing.
- Improve dashboard documentation and visual presentation.

## 👨‍💻 Author

**Satyam Malakar**

B.Tech in Computer Science | 2026

**Project:** Synthetic Reality Lab — Retail Data Analytics