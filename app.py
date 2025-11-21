import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from agents.data_analysis_agent import DataAnalysisAgent
from agents.forecasting_agent import ForecastingAgent
from agents.recommendation_agent import RecommendationAgent
from agents.risk_agent import RiskAgent
from utils.helpers import load_data

st.set_page_config(page_title="AI Business Decision-Making Agent", layout="wide", page_icon="💼")

# ---------------- Header ----------------
st.markdown("<h1 style='text-align: center; color: #4B0082;'>💼 AI Business Decision-Making Agent</h1>", unsafe_allow_html=True)
st.markdown("---")

# ---------------- File Upload ----------------
uploaded_file = st.file_uploader("📂 Upload your business CSV data", type="csv")

if uploaded_file:
    data = load_data(uploaded_file)

    # ---------------- Raw Data ----------------
    with st.expander("📊 Raw Data"):
        st.dataframe(data)

    # ---------------- Agents ----------------
    # Initialize agents
    analysis_agent = DataAnalysisAgent(data)
    forecast_agent = ForecastingAgent(data)
    rec_agent = RecommendationAgent(data)
    risk_agent = RiskAgent(data)

    # ---------------- Data Summary ----------------
    st.subheader("📈 Data Summary & Trends")
    summary = analysis_agent.get_summary()
    st.dataframe(summary.style.background_gradient(cmap='Purples'))

    # Trends - line charts
    st.markdown("#### 🔹 Trends Visualization")
    cols = st.columns(2)
    for i, col_name in enumerate(data.columns[1:]):
        with cols[i % 2]:
            st.line_chart(data[col_name], height=250, use_container_width=True)
    
    # ---------------- Forecast ----------------
    st.subheader("📊 Forecasting")
    forecast_agent.train_model()
    next_month_sales = forecast_agent.predict_next(months_ahead=1)[0]
    st.metric(label="Next Month Predicted Sales", value=f"${next_month_sales:,.2f}")

    # ---------------- Recommendations ----------------
    st.subheader("💡 Business Recommendations")
    recs = rec_agent.suggest_strategy()
    if recs:
        for r in recs:
            st.success(f"✅ {r}")
    else:
        st.info("All metrics are healthy! No immediate actions required.")

    # ---------------- Risks ----------------
    st.subheader("⚠️ Potential Risks")
    risks = risk_agent.check_risk()
    if risks:
        for r in risks:
            st.error(f"❌ {r}")
    else:
        st.success("No major risks detected!")

    # ---------------- Optional: Feature Correlation Heatmap ----------------
    st.subheader("📌 Feature Correlation Heatmap")
    numeric_data = data.select_dtypes(include=np.number)
    corr = numeric_data.corr()
    fig, ax = plt.subplots(figsize=(8,6))
    sns.heatmap(corr, annot=True, cmap="Purples", ax=ax)
    st.pyplot(fig)

    # ---------------- Footer ----------------
    st.markdown("---")
    
