# src/calculator.py
# ─────────────────────────────────────────────────────────
# FINANCIAL CALCULATOR MODULE
# This file contains all the mathematical functions for
# our AI Investment Decision Agent.
# ─────────────────────────────────────────────────────────


def calculate_roi(initial_investment, annual_revenue, annual_cost, project_life):
    """
    Calculates Return on Investment (ROI).

    Formula:
        Net Profit Per Year = Annual Revenue - Annual Cost
        Total Profit        = Net Profit Per Year x Project Life
        ROI (%)             = (Total Profit / Initial Investment) x 100
    """

    # Step 1: Calculate how much profit is made each year
    annual_net_profit = annual_revenue - annual_cost

    # Step 2: Calculate total profit over the entire project life
    total_profit = annual_net_profit * project_life

    # Step 3: Calculate ROI as a percentage
    roi = (total_profit / initial_investment) * 100

    # Step 4: Return both ROI and annual net profit
    # (we'll need annual_net_profit in other functions too)
    return round(roi, 2), round(annual_net_profit, 2)


def calculate_payback_period(initial_investment, annual_net_profit):
    """
    Calculates how many years it takes to recover the initial investment.

    Formula:
        Payback Period = Initial Investment / Annual Net Profit
    """

    # Guard clause: avoid division by zero
    # If annual profit is 0 or negative, payback period is infinite
    if annual_net_profit <= 0:
        return None   # None means "cannot be calculated"

    payback = initial_investment / annual_net_profit

    return round(payback, 2)


def calculate_npv_and_dcf(initial_investment, annual_net_profit,
                           discount_rate, growth_rate, project_life):
    """
    Calculates Net Present Value (NPV) and DCF Value.

    For each year:
        Growing Cash Flow = Annual Net Profit x (1 + growth_rate)^(year - 1)
        Present Value     = Growing Cash Flow / (1 + discount_rate)^year

    DCF Value = Sum of all Present Values
    NPV       = DCF Value - Initial Investment
    """

    # Convert percentages to decimals
    # Example: 10% becomes 0.10 so we can use it in formulas
    r = discount_rate / 100
    g = growth_rate / 100

    # We'll store each year's data in a list of dictionaries
    # A dictionary is like a labeled box: {"year": 1, "cash_flow": 1500}
    yearly_data = []

    # This variable accumulates (adds up) the present value each year
    total_present_value = 0

    # Loop through each year of the project
    for year in range(1, project_life + 1):
        # range(1, 6) gives us: 1, 2, 3, 4, 5 for a 5-year project

        # Step 1: Calculate cash flow for this year (applying growth)
        # In Year 1: profit × (1+g)^0 = profit × 1 = profit (no change)
        # In Year 2: profit × (1+g)^1 = profit grows by growth rate
        # In Year 3: profit × (1+g)^2 = profit grows even more
        cash_flow = annual_net_profit * ((1 + g) ** (year - 1))

        # Step 2: Discount this cash flow to present value
        # The further in the future, the less it's worth today
        present_value = cash_flow / ((1 + r) ** year)

        # Step 3: Add this year's present value to our running total
        total_present_value += present_value

        # Step 4: Save this year's data for displaying in a table later
        yearly_data.append({
            "Year": year,
            "Cash Flow (₹)": round(cash_flow, 2),
            "Present Value (₹)": round(present_value, 2)
        })

    # DCF Value = total of all discounted cash flows
    dcf_value = total_present_value

    # NPV = what you gain ABOVE your investment (in today's money)
    npv = dcf_value - initial_investment

    return round(npv, 2), round(dcf_value, 2), yearly_data




