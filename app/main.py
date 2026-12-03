"""Streamlit dashboard shell. No market data is connected in Phase 1."""

import streamlit as st

from config.settings import STRATEGY

st.set_page_config(page_title="MNQ Market Intelligence", page_icon="📊", layout="wide")
st.title("MNQ Market Intelligence")
st.caption("Analysis and reporting only — no brokerage connection or trade execution.")
st.info("Phase 1 shell: no market data, market analysis, or trade signals are available yet.")

overview, risk, progress = st.tabs(["Market Overview", "Risk Calculator", "Project Progress"])

with overview:
    st.subheader("Market Overview")
    st.write("Market bias: **Unavailable — data connection not configured**")
    st.write("Data status: **No market data loaded**")
    st.write("Report timezone: **Hawaii Standard Time (Pacific/Honolulu)**")
    st.write("Historical and delayed data ingestion is planned for Phase 2.")

with risk:
    st.subheader("Position risk estimate")
    st.write("Price risk only; commissions and slippage are not configured.")
    stop_points = st.number_input("Stop distance (index points)", min_value=1.0, max_value=500.0, value=60.0, step=1.0)
    amount = STRATEGY.risk_before_costs(stop_points)
    col1, col2, col3 = st.columns(3)
    col1.metric("Contracts", STRATEGY.contracts)
    col2.metric("Stop distance", f"{stop_points:.0f} points")
    col3.metric("Risk before costs", f"${amount:,.2f}")
    if STRATEGY.stop_is_within_rules(stop_points):
        st.success(f"Within the {STRATEGY.minimum_stop_points:.0f}–{STRATEGY.maximum_stop_points:.0f}-point stop range.")
    else:
        st.warning(f"Outside the {STRATEGY.minimum_stop_points:.0f}–{STRATEGY.maximum_stop_points:.0f}-point stop range.")
    st.caption("Risk = stop points × contracts × $2 per point per contract. Two contracts risk $200/$240/$300 at 50/60/75 points, before costs.")

with progress:
    st.subheader("Build phases")
    st.markdown("- **Phase 1 — Foundation:** starter implemented; local verification remains\n- Phase 2 — Market data\n- Phase 3 — Strategy engine\n- Phase 4 — Backtesting\n- Phase 5 — Dashboard and PDFs\n- Phase 6 — AI explanations\n- Phase 7 — Automation\n- Phase 8 — Final validation")
