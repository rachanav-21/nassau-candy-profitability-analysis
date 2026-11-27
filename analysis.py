
import pandas as pd
import numpy as np
from pathlib import Path

SOURCE = Path("Nassau Candy Distributor(1).csv")
OUT = Path("outputs")
OUT.mkdir(exist_ok=True)
df = pd.read_csv(SOURCE)
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True, errors="coerce")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True, errors="coerce")
df["Gross Margin"] = df["Gross Profit"] / df["Sales"].replace(0, np.nan)
df["Profit per Unit"] = df["Gross Profit"] / df["Units"].replace(0, np.nan)
assert (df["Sales"] > 0).all(), "Nonpositive sales found"
assert (df["Units"] > 0).all(), "Nonpositive units found"
assert np.allclose(df["Sales"] - df["Cost"], df["Gross Profit"]), "Profit reconciliation failed"
product = df.groupby(["Division","Product ID","Product Name"]).agg(
    Revenue=("Sales","sum"), Cost=("Cost","sum"), Gross_Profit=("Gross Profit","sum"),
    Units=("Units","sum"), Transactions=("Row ID","count")).reset_index()
product["Gross_Margin"] = product["Gross_Profit"] / product["Revenue"]
product["Profit_per_Unit"] = product["Gross_Profit"] / product["Units"]
product["Revenue_Contribution"] = product["Revenue"] / df["Sales"].sum()
product["Profit_Contribution"] = product["Gross_Profit"] / df["Gross Profit"].sum()
product.sort_values("Gross_Profit", ascending=False).to_csv(OUT/"product_profitability.csv", index=False)
division = df.groupby("Division").agg(Revenue=("Sales","sum"), Cost=("Cost","sum"), Gross_Profit=("Gross Profit","sum"), Units=("Units","sum")).reset_index()
division["Gross_Margin"] = division["Gross_Profit"] / division["Revenue"]
division.to_csv(OUT/"division_performance.csv", index=False)
print("Rows:", len(df), "Revenue:", df.Sales.sum(), "Gross profit:", df["Gross Profit"].sum(),
      "Gross margin:", df["Gross Profit"].sum()/df.Sales.sum())
