# 🏠 Autonomous Property Investment Agent

An AI-powered agent that scans property listings, models ROI, checks zoning, and delivers a daily digest of qualifying investment deals.

**Stack:** Python · Groq API (LLaMA 3 70B) · HTML Report Generation

---

## How It Works

```
Listings Data → ROI Calculator → Zoning Check → Groq AI Reasoning → HTML Digest
```

1. Loads property listings (real scraping / mock data)
2. Calculates ROI for each property autonomously
3. Checks zoning eligibility (duplex, subdivision rules)
4. Sends qualifying deals to Groq AI for investment reasoning
5. Generates a professional HTML email digest

---

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set your Groq API key (free at console.groq.com)
export GROQ_API_KEY=your_key_here

# 3. Run the agent
python main.py
```

---

## Project Structure

```
property-agent/
├── main.py                  # Entry point — runs full pipeline
├── roi_calculator.py        # Financial modelling + zoning logic
├── analyzer.py              # Groq AI reasoning layer
├── report_generator.py      # HTML email digest builder
├── requirements.txt
└── data/
    └── sample_listings.json # Property listings (mock data)
```

---

## Configuration

In `main.py`:

```python
MIN_ROI_THRESHOLD = 15.0    # Only show deals above this %
MAX_PRICE = 2_000_000       # Max property price (AUD)
```

---

## Output

Running `main.py` produces:
- Terminal output showing each property analysed
- `digest_YYYYMMDD.html` — a professional HTML report with all qualifying deals

Each deal in the report includes:
- Address, strategy, buy price, dev cost, est. sale value, ROI%
- AI-generated investment summary (Groq LLaMA 3)
- Confidence score, key risks, analyst note

---

## Extending to Production

| Feature | How |
|---|---|
| Live listings | Domain.com.au API or REA Group scraper |
| Sold prices | CoreLogic API |
| Real zoning data | NSW Planning Portal API |
| Email delivery | SMTP / SendGrid |
| Daily scheduling | `schedule` library or cron job |
| Cloud hosting | Railway, Render, or AWS Lambda |
