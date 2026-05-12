"""
main.py
Autonomous Property Investment Agent
Entry point — run this to execute the full pipeline.

Usage:
    python main.py

Set your Groq API key:
    export GROQ_API_KEY=your_key_here
    or paste it directly in analyzer.py
"""

import json
import os
import time
from datetime import datetime

from roi_calculator import calculate_roi, check_zoning_eligibility, recommend_strategy
from analyzer import analyze_property
from report_generator import generate_html_report, save_report

# ── Config ──────────────────────────────────────────────
MIN_ROI_THRESHOLD = 15.0       # Only surface deals above this %
MAX_PRICE = 2_000_000          # Filter: under $2M AUD
DATA_FILE = "data/sample_listings.json"
# ────────────────────────────────────────────────────────


def load_listings(path: str) -> list:
    with open(path, "r") as f:
        return json.load(f)


def run_agent():
    print("\n" + "═" * 60)
    print("  AUTONOMOUS PROPERTY INVESTMENT AGENT")
    print(f"  {datetime.now().strftime('%d %B %Y — %H:%M:%S')}")
    print("═" * 60)

    # ── Step 1: Load listings ────────────────────────────
    print("\n[1/4] Loading property listings...")
    listings = load_listings(DATA_FILE)
    print(f"      → {len(listings)} properties loaded")

    # Filter by price
    listings = [p for p in listings if p["price"] <= MAX_PRICE]
    print(f"      → {len(listings)} properties under ${MAX_PRICE:,} AUD")

    # ── Step 2: Run financial models ─────────────────────
    print("\n[2/4] Running financial models + zoning checks...")
    candidates = []

    for prop in listings:
        roi = calculate_roi(prop["price"], prop["dev_cost_estimate"], prop["est_sale_value"])
        zoning = check_zoning_eligibility(prop)
        strategy = recommend_strategy(prop, zoning)

        status = "✅" if roi["roi_percent"] >= MIN_ROI_THRESHOLD else "✗ "
        print(f"      {status} {prop['address'][:45]:<45} ROI: {roi['roi_percent']:>6.1f}%")

        if roi["roi_percent"] >= MIN_ROI_THRESHOLD:
            candidates.append({
                "property": prop,
                "roi": roi,
                "zoning": zoning,
                "strategy": strategy
            })

    print(f"\n      → {len(candidates)} deals cleared {MIN_ROI_THRESHOLD}% ROI threshold")

    if not candidates:
        print("\n  No qualifying deals today. Agent exiting.")
        return

    # Sort best ROI first
    candidates.sort(key=lambda x: x["roi"]["roi_percent"], reverse=True)

    # ── Step 3: AI Analysis via Groq ─────────────────────
    print(f"\n[3/4] Running AI analysis on {len(candidates)} deals via Groq...")

    qualified_deals = []
    for i, deal in enumerate(candidates, 1):
        prop = deal["property"]
        print(f"      Analysing deal {i}/{len(candidates)}: {prop['suburb']}...", end=" ", flush=True)

        ai_result = analyze_property(
            prop,
            deal["roi"],
            deal["zoning"],
            deal["strategy"]
        )
        deal["ai_analysis"] = ai_result
        qualified_deals.append(deal)

        score = ai_result.get("confidence_score", 0)
        print(f"confidence {score}/10")
        time.sleep(0.5)  # Avoid rate limiting

    # ── Step 4: Generate Report ──────────────────────────
    print("\n[4/4] Generating HTML digest report...")
    html = generate_html_report(qualified_deals)
    filename = save_report(html)
    print(f"      → Report saved: {filename}")

    # ── Summary ──────────────────────────────────────────
    print("\n" + "═" * 60)
    print(f"  ✅ AGENT COMPLETE — {len(qualified_deals)} deals in today's digest")
    print(f"  📧 Report: {filename}")
    print("  📊 Top Deals:")
    for d in qualified_deals[:3]:
        print(f"     • {d['property']['suburb']:<20} {d['roi']['roi_percent']}% ROI  |  {d['strategy']}")
    print("═" * 60 + "\n")

    return filename


if __name__ == "__main__":
    run_agent()
