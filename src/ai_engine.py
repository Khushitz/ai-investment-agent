# src/ai_engine.py
# ─────────────────────────────────────────────────────────
# AI RECOMMENDATION ENGINE
# Uses Groq API (free, fast, works in India)
# Model: Llama 3 by Meta, hosted on Groq
# ─────────────────────────────────────────────────────────

import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


def generate_investment_report(project_name, initial_investment,
                                annual_revenue, annual_cost,
                                project_life, discount_rate, growth_rate,
                                roi, payback_period, npv, dcf_value,
                                verdict, advice):
    """
    Generates a professional AI investment report using Groq + Llama 3.

    Groq is a free AI API that works reliably in India.
    Llama 3 is Meta's open-source language model — very capable.

    Returns:
        report_text : The AI-generated report string
        error       : None if success, error message string if failed
    """

    try:
        # Step 1: Read Groq API key from .env
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY not found! "
                "Please add it to your .env file."
            )

        # Step 2: Create Groq client
        # This is like opening a phone line to Groq's servers
        client = Groq(api_key=api_key)

        # Step 3: Build our detailed prompt
        # We use a "system" message to set the AI's role
        # and a "user" message with the actual financial data
        system_message = (
            "You are a Senior Investment Analyst with 15 years of "
            "experience in financial consulting and venture capital. "
            "You write clear, professional investment reports that "
            "non-finance clients can understand."
        )

        user_message = f"""
A client has submitted the following investment proposal for review.

PROJECT DETAILS:
- Project Name         : {project_name}
- Initial Investment   : Rs.{initial_investment:,.2f}
- Annual Revenue       : Rs.{annual_revenue:,.2f}
- Annual Operating Cost: Rs.{annual_cost:,.2f}
- Project Life         : {project_life} years
- Discount Rate        : {discount_rate}%
- Revenue Growth Rate  : {growth_rate}%

CALCULATED FINANCIAL METRICS:
- Annual Net Profit    : Rs.{annual_revenue - annual_cost:,.2f}
- Return on Investment : {roi}%
- Payback Period       : {payback_period} years
- DCF Value            : Rs.{dcf_value:,.2f}
- Net Present Value    : Rs.{npv:,.2f}
- System Verdict       : {verdict}

ANALYST NOTES: {advice}

Write a professional investment report with exactly these 5 sections:

1. EXECUTIVE SUMMARY (2-3 sentences)
2. FINANCIAL PERFORMANCE ANALYSIS (analyse ROI, Payback, NPV briefly)
3. KEY STRENGTHS (2-3 bullet points)
4. KEY RISKS & CONCERNS (2-3 bullet points)
5. FINAL RECOMMENDATION (one clear paragraph)

Keep total under 350 words. Be direct and professional.
Use Rs. for currency formatting.
"""

        # Step 4: Send to Groq and get response
        # chat.completions.create() is the main API call
        # messages is a list — this is how AI chat APIs work
        # role "system" = instructions for the AI
        # role "user"   = the actual request
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",    # Free Llama 3 model on Groq
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user",   "content": user_message}
            ],
            temperature=0.7,            # 0 = robotic, 1 = creative, 0.7 = balanced
            max_tokens=500              # Limit response length
        )

        # Step 5: Extract the text from the response
        # completion.choices[0] = first (and only) response
        # .message.content = the actual text
        report_text = completion.choices[0].message.content

        return report_text, None

    except Exception as e:
        return None, f"Could not generate AI report: {str(e)}"