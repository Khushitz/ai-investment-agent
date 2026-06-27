# src/feasibility.py
# ─────────────────────────────────────────────────────────
# FEASIBILITY ANALYSIS MODULE
# This file judges the financial metrics and produces
# a score-based investment recommendation.
# ─────────────────────────────────────────────────────────


def analyze_roi(roi):
    """
    Scores the ROI and returns a label and points.

    Returns:
        label  : Human-readable judgment (e.g. "Excellent")
        points : Numeric score used for overall verdict
    """

    if roi > 50:
        return "Excellent 🟢", 3
    elif roi >= 20:
        return "Good 🟡", 2
    elif roi >= 0:
        return "Weak 🟠", 1
    else:
        return "Loss 🔴", 0


def analyze_payback(payback_period):
    """
    Scores the Payback Period.

    Lower payback = better score (you recover money faster).
    If payback is None (negative profit), it scores 0.
    """

    # Handle the case where payback couldn't be calculated
    if payback_period is None:
        return "Not Calculable 🔴", 0

    if payback_period < 3:
        return "Excellent 🟢", 3
    elif payback_period <= 5:
        return "Good 🟡", 2
    elif payback_period <= 7:
        return "Moderate 🟠", 1
    else:
        return "Poor 🔴", 0


def analyze_npv(npv):
    """
    Scores the NPV.

    Positive NPV = investment creates value above the discount rate.
    Negative NPV = investment destroys value.
    """

    if npv > 0:
        return "Value Creating 🟢", 2
    elif npv == 0:
        return "Break Even 🟡", 1
    else:
        return "Value Destroying 🔴", 0


def get_final_verdict(total_score, max_score=8):
    """
    Converts total score into a final investment recommendation.

    We calculate score as a percentage of max possible score,
    then assign a verdict based on that percentage.
    """

    # Convert score to percentage for flexible comparison
    score_pct = (total_score / max_score) * 100

    if score_pct >= 75:
        verdict = "STRONG INVESTMENT ✅"
        advice  = ("This project shows strong financial fundamentals. "
                   "ROI is attractive, payback is quick, and NPV is positive. "
                   "Recommended for investment.")
        color   = "green"

    elif score_pct >= 45:
        verdict = "MODERATE INVESTMENT ⚠️"
        advice  = ("This project has potential but comes with notable risks. "
                   "Consider negotiating better terms or reducing costs "
                   "before committing fully.")
        color   = "orange"

    else:
        verdict = "POOR INVESTMENT ❌"
        advice  = ("This project does not meet minimum investment criteria. "
                   "The returns are insufficient relative to the risk and "
                   "capital required. Consider alternative opportunities.")
        color   = "red"

    return verdict, advice, color


def run_feasibility_analysis(roi, payback_period, npv):
    """
    MASTER FUNCTION — runs all checks and returns complete analysis.

    This is the only function the rest of the app needs to call.
    It bundles everything into one clean dictionary.

    A dictionary in Python is like a labeled filing cabinet:
      result["verdict"] gives you the verdict
      result["total_score"] gives you the score
      ...and so on
    """

    # Run each individual analysis
    roi_label,     roi_points     = analyze_roi(roi)
    payback_label, payback_points = analyze_payback(payback_period)
    npv_label,     npv_points     = analyze_npv(npv)

    # Add up total score
    total_score = roi_points + payback_points + npv_points

    # Get final verdict based on total score
    verdict, advice, color = get_final_verdict(total_score)

    # Bundle everything into one dictionary and return it
    result = {
        "roi_label"     : roi_label,
        "roi_points"    : roi_points,
        "payback_label" : payback_label,
        "payback_points": payback_points,
        "npv_label"     : npv_label,
        "npv_points"    : npv_points,
        "total_score"   : total_score,
        "max_score"     : 8,
        "verdict"       : verdict,
        "advice"        : advice,
        "color"         : color
    }

    return result