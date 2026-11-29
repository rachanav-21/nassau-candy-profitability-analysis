# Nassau Candy Distributor – Product Profitability & Margin Analysis

## Live Dashboard

**Streamlit App:** https://4u2mbko8r7zqevejyhpbcj.streamlit.app/

## Project Overview

The Nassau Candy Distributor project is a Python-based data analytics application designed to analyze product sales, costs, gross profit, and profit margins.

The project aims to identify profitable products, evaluate division-wise performance, detect low-margin products, and understand profit concentration through an interactive dashboard.

## Objectives

- Analyze product-wise sales and profitability.
- Calculate revenue, cost, gross profit, and gross profit margin.
- Compare performance across different business divisions.
- Identify products with low profit margins.
- Analyze profit contribution from top-performing products.
- Present business insights through an interactive dashboard.

## Technologies Used

| Technology                | Purpose                                |
| ------------------------- | -------------------------------------- |
| Python                    | Backend programming and business logic |
| Streamlit                 | Interactive dashboard development      |
| Pandas                    | Data cleaning and analysis             |
| CSV                       | Dataset storage                        |
| Git and GitHub            | Version control and project hosting    |
| Streamlit Community Cloud | Application deployment                 |

## Dashboard Features

### 1. Product Profitability Analysis

Analyzes individual products based on revenue, cost, gross profit, and gross profit margin.

### 2. Division Performance

Compares the performance of Chocolate, Other, and Sugar divisions based on revenue, profit, and margins.

### 3. Cost and Margin Diagnostics

Identifies products with low profit margins and highlights areas that may require cost or pricing improvements.

### 4. Profit Concentration

Analyzes how much of the total gross profit is contributed by the top-performing products.

### 5. Interactive Filters

- Date range selection
- Division selection
- Profit margin threshold
- Product search
- Filtered CSV download

## Key Business Insights

The analysis produced the following findings:

| Metric               |     Result |
| -------------------- | ---------: |
| Total Records        |     10,194 |
| Unique Products      |         15 |
| Business Divisions   |          3 |
| Total Revenue        | 141,783.63 |
| Total Cost           |  48,340.83 |
| Total Gross Profit   |  93,442.80 |
| Overall Gross Margin |     65.91% |

Additional insights:

- Chocolate contributes approximately 92.88% of total revenue.
- Kazookles has a gross profit margin of 7.69%, indicating a potential margin risk.
- The top five products contribute approximately 95.06% of total gross profit.

Note: The dataset does not specify a currency.

## Project Structure

```text
nassau-candy-profitability-analysis/
│
├── app.py
├── analysis.py
├── requirements.txt
├── README.md
├── cleaned_data.csv
├── analysis.xlsx
└── charts/
```

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/rachanav-21/nassau-candy-profitability-analysis.git
```

### Step 2: Navigate to the Project Folder

```bash
cd nassau-candy-profitability-analysis
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Streamlit Application

```bash
streamlit run app.py
```

The dashboard will open in your browser, usually at:

```text
http://localhost:8501
```

## Business Value

This dashboard helps users understand product-level profitability, compare business divisions, identify low-margin products, and recognize profit concentration.

It supports data-driven decision-making by presenting business performance in an interactive and understandable format.

## Conclusion

The Nassau Candy Distributor project demonstrates the practical application of Python, Pandas, and Streamlit in business data analytics.

It transforms raw sales data into meaningful insights through data analysis, visualization, and interactive dashboard functionality.

## Author

**Project:** Nassau Candy Distributor – Product Profitability & Margin Analysis

**Repository:** [https://github.com/rachanav-21/nassau-candy-profitability-analysis](https://github.com/rachanav-21/nassau-candy-profitability-analysis)
