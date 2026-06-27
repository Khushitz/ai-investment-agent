# app.py
# ─────────────────────────────────────────────────────────
# MAIN STREAMLIT DASHBOARD
# This is the entry point of our web application.
# Run with: streamlit run app.py
# ─────────────────────────────────────────────────────────

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Import our custom modules
from src.calculator import (calculate_roi,
                             calculate_payback_period,
                             calculate_npv_and_dcf)
from src.feasibility import run_feasibility_analysis
from src.ai_engine import generate_investment_report


# ── PAGE CONFIGURATION ────────────────────────────────────
# This must be the FIRST streamlit command in the file
# It sets the browser tab title and page layout
st.set_page_config(
    page_title="AI Investment Decision Agent",
    page_icon="🤖",
    layout="wide"          # "wide" uses full browser width
)


# ── HEADER SECTION ────────────────────────────────────────
st.title("🤖 AI Investment Decision Agent")
st.markdown(
    "Enter your project details below and let AI analyze "
    "whether it's a worthy investment."
)
st.divider()   # draws a horizontal line


# ── INPUT SECTION ─────────────────────────────────────────
# st.sidebar puts widgets in the left panel
# This keeps inputs separate from results — clean UI design
st.sidebar.header("📋 Project Inputs")
st.sidebar.markdown("Fill in your project details:")

# Text input for project name
project_name = st.sidebar.text_input(
    label="Project Name",
    value="My Business Project",    # default value shown on load
    help="Give your investment project a name"
)

# number_input creates a numeric field with up/down arrows
# min_value prevents negative investments
# step controls how much it increases when you click the arrow
initial_investment = st.sidebar.number_input(
    label="Initial Investment (₹)",
    min_value=1000.0,
    max_value=100000000.0,
    value=500000.0,          # default: ₹5 lakhs
    step=10000.0,
    help="Total upfront money you will invest"
)

annual_revenue = st.sidebar.number_input(
    label="Annual Revenue (₹)",
    min_value=0.0,
    max_value=100000000.0,
    value=300000.0,          # default: ₹3 lakhs
    step=10000.0,
    help="Total money earned per year from this project"
)

annual_cost = st.sidebar.number_input(
    label="Annual Operating Cost (₹)",
    min_value=0.0,
    max_value=100000000.0,
    value=150000.0,          # default: ₹1.5 lakhs
    step=10000.0,
    help="Total expenses per year (salaries, rent, etc.)"
)

project_life = st.sidebar.slider(
    label="Project Life (Years)",
    min_value=1,
    max_value=20,
    value=5,                 # default: 5 years
    help="How many years will this project run?"
)

discount_rate = st.sidebar.slider(
    label="Discount Rate (%)",
    min_value=1,
    max_value=30,
    value=10,                # default: 10%
    help="Your expected minimum return rate (e.g. FD rate = 7%)"
)

growth_rate = st.sidebar.slider(
    label="Revenue Growth Rate (%)",
    min_value=0,
    max_value=30,
    value=5,                 # default: 5%
    help="Expected annual growth in revenue/profit"
)

# Big green button — analysis runs when user clicks this
analyse_button = st.sidebar.button(
    label="🔍 Analyse Investment",
    type="primary",          # makes it green/highlighted
    use_container_width=True # stretches button to full sidebar width
)


# ── MAIN RESULTS SECTION ──────────────────────────────────
# Everything below only runs AFTER the button is clicked
# "analyse_button" is True when clicked, False otherwise

if analyse_button:

    # Basic validation — revenue must be more than cost
    if annual_revenue <= annual_cost:
        st.error(
            "⚠️ Annual Revenue must be greater than Annual Cost. "
            "A business with zero or negative profit cannot be analysed."
        )

    else:
        # Show a spinner while calculations run
        with st.spinner("Running financial analysis..."):

            # ── STEP 1: RUN ALL CALCULATIONS ──────────────
            roi, annual_net_profit = calculate_roi(
                initial_investment, annual_revenue,
                annual_cost, project_life
            )

            payback = calculate_payback_period(
                initial_investment, annual_net_profit
            )

            npv, dcf_value, yearly_data = calculate_npv_and_dcf(
                initial_investment, annual_net_profit,
                discount_rate, growth_rate, project_life
            )

            analysis = run_feasibility_analysis(roi, payback, npv)

        # ── STEP 2: SHOW VERDICT BANNER ───────────────────
        st.subheader("📊 Investment Analysis Results")

        # Color the verdict box based on recommendation
        # st.success = green, st.warning = yellow, st.error = red
        if analysis["color"] == "green":
            st.success(f"### {analysis['verdict']}")
        elif analysis["color"] == "orange":
            st.warning(f"### {analysis['verdict']}")
        else:
            st.error(f"### {analysis['verdict']}")

        st.markdown(f"*{analysis['advice']}*")
        st.divider()

        # ── STEP 3: SHOW KEY METRICS IN COLUMNS ──────────
        # st.columns splits the page into side-by-side sections
        # [1,1,1,1] means 4 equal columns
        col1, col2, col3, col4 = st.columns(4)

        # st.metric shows a big number with a label
        # delta shows a small colored indicator below the number
        with col1:
            st.metric(
                label="💰 ROI",
                value=f"{roi}%",
                delta=f"{analysis['roi_label']}"
            )

        with col2:
            payback_display = f"{payback} yrs" if payback else "N/A"
            st.metric(
                label="⏱️ Payback Period",
                value=payback_display,
                delta=f"{analysis['payback_label']}"
            )

        with col3:
            st.metric(
                label="📈 NPV",
                value=f"₹{npv:,.0f}",
                delta=f"{analysis['npv_label']}"
            )

        with col4:
            st.metric(
                label="💹 DCF Value",
                value=f"₹{dcf_value:,.0f}",
                delta=f"Score: {analysis['total_score']}/{analysis['max_score']}"
            )

        st.divider()

        # ── STEP 4: SHOW SCORE BREAKDOWN TABLE ───────────
        st.subheader("🎯 Feasibility Score Breakdown")

        # Create a DataFrame (table) from our analysis results
        # A DataFrame is like an Excel table in Python
        score_data = {
            "Metric":    ["ROI",
                          "Payback Period",
                          "Net Present Value",
                          "TOTAL"],
            "Value":     [f"{roi}%",
                          f"{payback} years",
                          f"₹{npv:,.0f}",
                          ""],
            "Rating":    [analysis["roi_label"],
                          analysis["payback_label"],
                          analysis["npv_label"],
                          analysis["verdict"]],
            "Score":     [f"{analysis['roi_points']}/3",
                          f"{analysis['payback_points']}/3",
                          f"{analysis['npv_points']}/2",
                          f"{analysis['total_score']}/8"]
        }

        # Convert dictionary to DataFrame and display as table
        score_df = pd.DataFrame(score_data)
        st.dataframe(score_df, use_container_width=True, hide_index=True)

        st.divider()

        # ── STEP 5: SHOW YEAR-BY-YEAR CHART ──────────────
        st.subheader("📈 Year-by-Year Cash Flow Analysis")

        # Convert yearly_data list into a DataFrame for charting
        yearly_df = pd.DataFrame(yearly_data)

        # Create a matplotlib figure with two bars per year
        fig, ax = plt.subplots(figsize=(10, 4))

        # X-axis positions for the bars
        years = yearly_df["Year"]
        x = range(len(years))
        width = 0.35            # width of each bar

        # Draw two sets of bars side by side
        bars1 = ax.bar(
            [i - width/2 for i in x],   # shift left
            yearly_df["Cash Flow (₹)"],
            width,
            label="Cash Flow",
            color="#2196F3",             # blue
            alpha=0.8
        )

        bars2 = ax.bar(
            [i + width/2 for i in x],   # shift right
            yearly_df["Present Value (₹)"],
            width,
            label="Present Value",
            color="#4CAF50",             # green
            alpha=0.8
        )

        # Chart labels and formatting
        ax.set_xlabel("Year")
        ax.set_ylabel("Amount (₹)")
        ax.set_title(f"Cash Flow vs Present Value — {project_name}")
        ax.set_xticks(list(x))
        ax.set_xticklabels([f"Year {y}" for y in years])
        ax.legend()
        ax.yaxis.set_major_formatter(
            plt.FuncFormatter(lambda val, _: f"₹{val:,.0f}")
        )
        plt.tight_layout()

        # Display the chart in Streamlit
        st.pyplot(fig)

        st.divider()

        # ── STEP 6: SHOW DETAILED DATA TABLE ──────────────
        st.subheader("📋 Detailed Year-by-Year Breakdown")
        st.dataframe(yearly_df, use_container_width=True, hide_index=True)

        st.divider()

        # ── STEP 7: GENERATE AI REPORT ───────────────────
        st.subheader("🤖 AI Investment Report")
        st.markdown("*Generating professional analysis using AI...*")

        with st.spinner("AI is writing your investment report..."):
            report, error = generate_investment_report(
                project_name=project_name,
                initial_investment=initial_investment,
                annual_revenue=annual_revenue,
                annual_cost=annual_cost,
                project_life=project_life,
                discount_rate=discount_rate,
                growth_rate=growth_rate,
                roi=roi,
                payback_period=payback,
                npv=npv,
                dcf_value=dcf_value,
                verdict=analysis["verdict"],
                advice=analysis["advice"]
            )

        if error:
            st.error(f"Could not generate AI report: {error}")
        else:
            # Display report in a nice info box
            st.markdown(report)

        # ── STEP 8: FOOTER ────────────────────────────────
        st.divider()
        st.markdown(
            "Built with ❤️ using Python, Streamlit & Groq AI | "
            "AI Investment Decision Agent"
        )

else:
    # This shows BEFORE the button is clicked
    # Give the user a friendly welcome message
    st.info(
        "👈 Fill in your project details in the sidebar on the left, "
        "then click **'Analyse Investment'** to get your AI-powered "
        "investment analysis."
    )

    # Show example use cases
    st.markdown("### 💡 What Can This Tool Analyse?")

    example_col1, example_col2, example_col3 = st.columns(3)

    with example_col1:
        st.markdown("""
        **🏪 Small Business**
        - Shop or restaurant
        - Service business
        - Local franchise
        """)

    with example_col2:
        st.markdown("""
        **🏗️ Real Estate**
        - Rental property
        - Commercial space
        - Land development
        """)

    with example_col3:
        st.markdown("""
        **💻 Startup / Tech**
        - SaaS product
        - E-commerce store
        - Mobile app
        """)