"""
analyzer.py
AI reasoning layer using Groq API.
"""

import json
import requests

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_API_KEY = ""   # console.groq.com → API Keys
MODEL = "llama-3.3-70b-versatile"


def analyze_property(property: dict, roi: dict, zoning: dict, strategy: str) -> dict:

    comp_sales_text = "\n".join([
        f"  - {s['address']}: ${s['price']:,} ({s['type']}, {s['date']})"
        for s in property.get("comp_sales", [])
    ])

    prompt = f"""You are a senior Australian property investment analyst.

PROPERTY: {property['address']}
Price: ${property['price']:,} AUD | Land: {property['land_size']}sqm | Days listed: {property['listed_days']}
Zoning: {zoning['zoning']} | Subdivision eligible: {zoning['subdivision_eligible']}
Strategy: {strategy}

Comparable sales:
{comp_sales_text}

Financials:
- Total Investment: ${roi['total_investment']:,}
- Est. Sale Value: ${roi['est_sale_value']:,}
- Gross Profit: ${roi['gross_profit']:,}
- Net ROI: {roi['roi_percent']}%

Respond ONLY in this exact JSON format, no extra text:
{{
  "summary": "2-3 sentence plain English investment summary",
  "risks": ["risk 1", "risk 2", "risk 3"],
  "confidence_score": 8,
  "analyst_note": "one sharp insight about this deal"
}}"""

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
        "max_tokens": 500
    }

    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        content = response.json()["choices"][0]["message"]["content"].strip()

        if "```" in content:
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]

        return json.loads(content.strip())

    except Exception as e:
        print(f"  [!] Groq API error for {property['id']}: {e}")
        return {
            "summary": "Analysis unavailable.",
            "risks": ["API error - manual review required"],
            "confidence_score": 0,
            "analyst_note": "Could not generate analysis."
        }