
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Nassau Candy | Profitability Intelligence", page_icon="🍬", layout="wide")
st.title("🍬 Nassau Candy Distributor")
st.caption("Product Profitability & Margin Intelligence | Decision-support dashboard")

@st.cache_data
def load_data(uploaded):
    if uploaded is not None:
        data = pd.read_csv(uploaded)
    else:
        candidates = [Path("cleaned_nassau_candy.csv"), Path("Nassau Candy Distributor(1).csv")]
        path = next((p for p in candidates if p.exists()), None)
        if path is None:
            st.error("Place cleaned_nassau_candy.csv beside app.py or upload the original CSV.")
            st.stop()
        data = pd.read_csv(path)
    data["Order Date"] = pd.to_datetime(data["Order Date"], dayfirst=True, errors="coerce")
    data["Ship Date"] = pd.to_datetime(data["Ship Date"], dayfirst=True, errors="coerce")
    data["Gross Margin"] = data["Gross Profit"] / data["Sales"].replace(0, np.nan)
    data["Profit per Unit"] = data["Gross Profit"] / data["Units"].replace(0, np.nan)
    data["Ship Lead Days"] = (data["Ship Date"] - data["Order Date"]).dt.days
    return data

with st.sidebar:
    st.header("Controls")
    uploaded = st.file_uploader("Upload CSV (optional)", type=["csv"])
    data = load_data(uploaded)
    min_date, max_date = data["Order Date"].min().date(), data["Order Date"].max().date()
    date_range = st.date_input("Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    divisions = sorted(data["Division"].dropna().unique().tolist())
    selected_divisions = st.multiselect("Division", divisions, default=divisions)
    margin_threshold = st.slider("Margin risk threshold (%)", 0, 100, 40, 1)
    product_search = st.text_input("Search product", placeholder="Enter product name")
    st.caption("All monetary figures use the currency units in the source dataset.")

if isinstance(date_range, tuple) and len(date_range) == 2:
    start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1]) + pd.Timedelta(days=1) - pd.Timedelta(seconds=1)
else:
    start, end = pd.Timestamp(min_date), pd.Timestamp(max_date) + pd.Timedelta(days=1)
f = data[(data["Order Date"] >= start) & (data["Order Date"] <= end) & data["Division"].isin(selected_divisions)].copy()
if product_search:
    f = f[f["Product Name"].str.contains(product_search, case=False, na=False)]

if f.empty:
    st.warning("No rows match the selected filters.")
    st.stop()

revenue, cost, profit = f["Sales"].sum(), f["Cost"].sum(), f["Gross Profit"].sum()
margin = profit/revenue if revenue else np.nan
units = f["Units"].sum()
c1,c2,c3,c4 = st.columns(4)
c1.metric("Revenue", f"{revenue:,.2f}")
c2.metric("Gross profit", f"{profit:,.2f}")
c3.metric("Gross margin", f"{margin:.1%}" if pd.notna(margin) else "—")
c4.metric("Units", f"{units:,.0f}")

tab1, tab2, tab3, tab4 = st.tabs(["Product profitability", "Division performance", "Cost & margin diagnostics", "Profit concentration"])
with tab1:
    st.subheader("Product-level profitability")
    p = f.groupby(["Division","Product ID","Product Name"]).agg(Revenue=("Sales","sum"), Cost=("Cost","sum"), Gross_Profit=("Gross Profit","sum"), Units=("Units","sum")).reset_index()
    p["Gross_Margin"] = p["Gross_Profit"]/p["Revenue"]
    p["Profit_per_Unit"] = p["Gross_Profit"]/p["Units"]
    p["Revenue_Contribution"] = p["Revenue"]/revenue
    p["Profit_Contribution"] = p["Gross_Profit"]/profit if profit else 0
    left,right = st.columns(2)
    with left:
        st.plotly_chart(px.bar(p.sort_values("Gross_Profit",ascending=False), x="Product Name", y="Gross_Profit", color="Division", title="Gross profit by product"), use_container_width=True)
    with right:
        st.plotly_chart(px.bar(p.sort_values("Gross_Margin",ascending=False), x="Product Name", y="Gross_Margin", color="Division", title="Gross margin by product", labels={"Gross_Margin":"Gross margin"}), use_container_width=True)
    st.dataframe(p.sort_values("Gross_Profit",ascending=False).style.format({"Revenue":"{:,.2f}","Cost":"{:,.2f}","Gross_Profit":"{:,.2f}","Gross_Margin":"{:.1%}","Profit_per_Unit":"{:,.2f}","Revenue_Contribution":"{:.1%}","Profit_Contribution":"{:.1%}"}), use_container_width=True)

with tab2:
    st.subheader("Division performance")
    d = f.groupby("Division").agg(Revenue=("Sales","sum"), Cost=("Cost","sum"), Gross_Profit=("Gross Profit","sum"), Units=("Units","sum")).reset_index()
    d["Gross_Margin"] = d["Gross_Profit"]/d["Revenue"]
    d["Revenue_Contribution"] = d["Revenue"]/revenue
    d["Profit_Contribution"] = d["Gross_Profit"]/profit if profit else 0
    st.plotly_chart(px.bar(d, x="Division", y=["Revenue","Gross_Profit"], barmode="group", title="Revenue versus gross profit"), use_container_width=True)
    st.plotly_chart(px.box(f, x="Division", y="Gross Margin", color="Division", title="Transaction-level gross margin distribution"), use_container_width=True)
    st.dataframe(d, use_container_width=True)

with tab3:
    st.subheader("Cost versus sales and margin risk")
    f["Risk Flag"] = np.where(f["Gross Margin"] < margin_threshold/100, "Below threshold", "At/above threshold")
    st.plotly_chart(px.scatter(f, x="Sales", y="Cost", color="Gross Margin", size="Units", hover_name="Product Name", hover_data=["Division","Gross Profit","Risk Flag"], title="Cost versus sales (bubble size = units)"), use_container_width=True)
    risk = f.groupby(["Division","Product Name"]).agg(Revenue=("Sales","sum"), Cost=("Cost","sum"), Gross_Profit=("Gross Profit","sum")).reset_index()
    risk["Gross_Margin"] = risk["Gross_Profit"]/risk["Revenue"]
    risk["Risk Flag"] = np.where(risk["Gross_Margin"] < margin_threshold/100, "Below threshold", "At/above threshold")
    st.dataframe(risk.sort_values("Gross_Margin"), use_container_width=True)
    st.caption("The threshold is a screening rule, not an automatic discontinuation decision. Validate product strategy, volume, and strategic role before acting.")

with tab4:
    st.subheader("Pareto concentration")
    p = f.groupby("Product Name").agg(Revenue=("Sales","sum"), Gross_Profit=("Gross Profit","sum")).reset_index()
    for metric in ["Revenue","Gross_Profit"]:
        q = p.sort_values(metric,ascending=False).copy()
        q["Cumulative share"] = q[metric].cumsum()/q[metric].sum()
        st.plotly_chart(px.bar(q, x="Product Name", y=metric, title=f"{metric.replace('_',' ')} by product") , use_container_width=True)
        st.plotly_chart(px.line(q, x="Product Name", y="Cumulative share", markers=True, title=f"Cumulative {metric.replace('_',' ').lower()} contribution"), use_container_width=True)
    st.caption("Concentration is calculated on the currently filtered dataset; high concentration can create dependency risk.")

st.divider()
st.subheader("Data-quality note")
st.write(f"Filtered records: {len(f):,}. Source date coverage: {data['Order Date'].min().date()} to {data['Order Date'].max().date()}.")
st.warning("The supplied Ship Date values fall in 2026–2030 while Order Date values fall in 2024–2025. Do not use shipping lead-time or delivery-efficiency findings until the source date convention is verified.")
st.download_button("Download filtered rows", f.to_csv(index=False).encode("utf-8"), "nassau_filtered_data.csv", "text/csv")
