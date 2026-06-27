# test_calculator.py
# We import our functions from the calculator module
from src.calculator import calculate_roi, calculate_payback_period, calculate_npv_and_dcf

# ── Test Values ──────────────────────────────
initial_investment = 500000   # ₹5,00,000
annual_revenue     = 300000   # ₹3,00,000
annual_cost        = 150000   # ₹1,50,000
project_life       = 5        # 5 years
discount_rate      = 10       # 10%
growth_rate        = 5        # 5%

# ── Run the calculations ──────────────────────
roi, annual_net_profit = calculate_roi(
    initial_investment, annual_revenue, annual_cost, project_life
)

payback = calculate_payback_period(initial_investment, annual_net_profit)

npv, dcf_value, yearly_data = calculate_npv_and_dcf(
    initial_investment, annual_net_profit, discount_rate, growth_rate, project_life
)

# ── Print Results ─────────────────────────────
print("=" * 40)
print("   INVESTMENT ANALYSIS RESULTS")
print("=" * 40)
print(f"Annual Net Profit : ₹{annual_net_profit:,.2f}")
print(f"ROI               : {roi}%")
print(f"Payback Period    : {payback} years")
print(f"DCF Value         : ₹{dcf_value:,.2f}")
print(f"NPV               : ₹{npv:,.2f}")
print("=" * 40)
print("\nYear-by-Year Breakdown:")
print("-" * 40)
for row in yearly_data:
    print(f"Year {row['Year']}: Cash Flow = ₹{row['Cash Flow (₹)']:,.2f} | PV = ₹{row['Present Value (₹)']:,.2f}")





# ── Add this at the top of test_calculator.py ──
from src.feasibility import run_feasibility_analysis

# ── Add this at the bottom of test_calculator.py ──
print("\n" + "=" * 40)
print("   FEASIBILITY ANALYSIS")
print("=" * 40)

analysis = run_feasibility_analysis(roi, payback, npv)

print(f"ROI Rating      : {analysis['roi_label']}     ({analysis['roi_points']}/3 pts)")
print(f"Payback Rating  : {analysis['payback_label']}  ({analysis['payback_points']}/3 pts)")
print(f"NPV Rating      : {analysis['npv_label']}      ({analysis['npv_points']}/2 pts)")
print(f"Total Score     : {analysis['total_score']}/{analysis['max_score']}")
print("-" * 40)
print(f"VERDICT         : {analysis['verdict']}")
print(f"ADVICE          : {analysis['advice']}")



# ── Add this import at the very top of test_calculator.py ──
from src.ai_engine import generate_investment_report

# ── Add this at the very bottom ──
print("\n" + "=" * 40)
print("   AI INVESTMENT REPORT")
print("=" * 40)

report, error = generate_investment_report(
    project_name       = "My Test Bakery",
    initial_investment = initial_investment,
    annual_revenue     = annual_revenue,
    annual_cost        = annual_cost,
    project_life       = project_life,
    discount_rate      = discount_rate,
    growth_rate        = growth_rate,
    roi                = roi,
    payback_period     = payback,
    npv                = npv,
    dcf_value          = dcf_value,
    verdict            = analysis["verdict"],
    advice             = analysis["advice"]
)

if error:
    print(f"ERROR: {error}")
else:
    print(report)