# Nassau Candy Distributor — Product Profitability Intelligence

## Included
- `app.py`: interactive Streamlit dashboard (4 modules)
- `analysis.py`: reproducible core analysis
- `cleaned_nassau_candy.csv`: cleaned dataset with derived metrics
- `nassau_candy_analysis.xlsx`: product, division, region, state, monthly and QA worksheets
- `research_paper.pdf`: EDA, methodology, findings, limitations and recommendations
- `executive_summary.docx`: stakeholder summary
- `Nassau Candy Distributor(1).csv`: original source dataset

## Run locally
1. Install Python 3.10+.
2. In this folder run: `pip install -r requirements.txt`
3. Run: `streamlit run app.py`
4. The app loads `cleaned_nassau_candy.csv` automatically. You may also upload a CSV from the sidebar.

## Analytical definitions
- Gross margin = total gross profit / total sales (weighted aggregate margin).
- Profit per unit = total gross profit / total units.
- Revenue contribution = product revenue / total revenue.
- Profit contribution = product gross profit / total gross profit.
- Margin volatility = standard deviation of monthly product-level gross margins; use caution for products with sparse monthly observations.

## Important data limitation
Order dates parse to 2024-01-02 through 2025-12-31. Ship dates parse to 2026-06-30 through 2030-06-28. This unusually large separation is present in the source data. Shipping lead-time and route-efficiency conclusions are therefore excluded pending source-system validation.

## Factory mapping
The prompt supplied factory coordinates and product-to-factory relationships, but the CSV does not contain a factory field or route/transport cost data. The supplied mapping is preserved as contextual project information and is not used to infer shipping efficiency or factory-level profitability.
