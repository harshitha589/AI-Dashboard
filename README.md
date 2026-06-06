# Global Happiness Insights Dashboard (2023)

## Project Overview

The Global Happiness Insights Dashboard is an interactive data visualization project developed using Python, Streamlit, Pandas, NumPy, and Plotly.

This dashboard analyzes the World Happiness Report 2023 dataset and provides insights into global happiness levels, economic indicators, social factors, and country rankings through interactive visualizations and key performance indicators (KPIs).

## Objectives

* Analyze global happiness data using data science techniques.
* Perform data cleaning and preparation.
* Calculate important key performance indicators (KPIs).
* Visualize relationships between happiness and various influencing factors.
* Develop an interactive dashboard for data exploration and analysis.

## Dataset Information

**Dataset Name:** World Happiness Report 2023

**Dataset File:** WHR2023.csv

The dataset contains information related to:

* Happiness Score
* GDP per Capita
* Social Support
* Healthy Life Expectancy
* Freedom to Make Life Choices
* Generosity
* Perceptions of Corruption

## Features

### Dataset Overview

* Number of rows and columns
* Column names
* Dataset preview

### Data Cleaning Summary

* Missing value analysis
* Duplicate row analysis
* Data cleaning report

### Statistical Summary

* Descriptive statistics of numerical features

### Key Performance Indicators (KPIs)

* Total Countries
* Average Happiness Score
* Happiest Country
* Least Happy Country

### Interactive Filters

* Metric Selection
* Top N Country Selection

### Visualizations

* Top Countries Analysis
* Bottom Countries Analysis
* GDP vs Happiness
* Freedom vs Happiness
* Generosity vs Happiness
* Corruption vs Happiness
* Correlation Matrix

### Key Findings

* Important insights obtained from the dataset


## Technologies Used

* Python
* Streamlit
* Pandas
* NumPy
* Plotly

## Project Structure

```text
AI_Dashboard/
│
├── ai_dashboard_app.py
├── AI_Dashboard.ipynb
├── WHR2023.csv
├── requirements.txt
├── README.md
└── screenshots/
```

## Installation

Install the required libraries using:

```bash
pip install -r requirements.txt
```

## How to Run the Project

### Step 1: Open Command Prompt

Navigate to the project folder.

### Step 2: Run the Dashboard

```bash
python -m streamlit run ai_dashboard_app.py
```

### Step 3: Open the Dashboard

After executing the command, Streamlit will generate a local URL. Open the URL in your web browser to view the dashboard.

## Dashboard Outputs

The dashboard provides:

* Dataset overview
* Data cleaning summary
* Statistical summary
* KPI analysis
* Interactive filtering
* Country ranking analysis
* Correlation analysis
* Data-driven insights

## Key Findings

1. Countries with higher GDP per capita generally tend to have higher happiness scores.

2. Freedom to make life choices positively influences happiness.

3. Economic and social indicators contribute significantly to overall well-being.

4. Happiness levels vary considerably across different countries.

## Conclusion

The Global Happiness Insights Dashboard helps users understand how economic and social indicators influence happiness levels across different countries. The project demonstrates data cleaning, exploratory data analysis, visualization, and dashboard development using Streamlit.

