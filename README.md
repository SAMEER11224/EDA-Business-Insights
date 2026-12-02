# Superstore Business Analytics Dashboard

## Project Overview

An interactive Business Intelligence dashboard designed to analyze retail sales, profitability, customer behavior, and business performance using the Superstore dataset.

The project combines Exploratory Data Analysis (EDA) with an interactive dashboard featuring a premium Black & Gold interface.

## Project Objectives

- Analyze overall sales and profitability.
- Identify high-performing categories and products.
- Evaluate regional business performance.
- Understand monthly sales and profit trends.
- Generate actionable business insights.
- Build an interactive business analytics dashboard.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- HTML & CSS
- Jupyter Notebook
- Git & GitHub

## Dashboard Features

- Interactive Year, Region, and Category filters.
- Six dynamic KPI cards.
- Monthly Sales and Profit Trend.
- Category-wise Sales and Profit Analysis.
- Region-wise Sales and Profit Analysis.
- Sales Distribution Donut Chart.
- Top 10 Products by Sales.
- Dynamic Business Insights.
- Custom Black & Gold dashboard theme.

## Key Performance Indicators

| KPI | Overall Value |
|---|---:|
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Total Orders | 5,009 |
| Total Customers | 793 |
| Profit Margin | 12.47% |
| Average Order Value | $458.61 |

## Key Business Findings

- Technology generates the highest sales and profit among product categories.
- The West region leads in overall sales and profitability.
- Furniture generates the lowest total profit among categories.
- The Central region generates the lowest total profit among regions.
- 2017 recorded the highest annual sales and profit.

## Project Structure

```text
EDA_Business_Insights/
│
├── .streamlit/
│   └── config.toml
├── Dataset/
│   └── superstore.csv
├── EDA_Analysis.ipynb
├── dashboard.py
├── style.css
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

Run the Streamlit dashboard:

```bash
python -m streamlit run dashboard.py
```

Open the dashboard using the local URL displayed in the terminal.

## Future Improvements

- Sales forecasting using Machine Learning.
- Advanced customer segmentation.
- Automated business recommendations.
- Cloud deployment.

## Author

**Sameer Shaikh**

B.Tech Computer Science and Engineering  
Aspiring Data Analyst & Data Scientist