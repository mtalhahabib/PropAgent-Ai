"""
report_generator.py
Generates a professional HTML email digest from qualified deals.
"""

from datetime import datetime


def generate_html_report(deals: list) -> str:
    date_str = datetime.now().strftime("%d %B %Y")
    deal_count = len(deals)

    deal_blocks = ""
    for i, deal in enumerate(deals, 1):
        p = deal["property"]
        roi = deal["roi"]
        zoning = deal["zoning"]
        ai = deal["ai_analysis"]
        strategy = deal["strategy"]

        roi_color = "#00c896" if roi["roi_percent"] >= 20 else "#f0a500"
        confidence_color = "#00c896" if ai["confidence_score"] >= 7 else "#f0a500"

        risks_html = "".join(f'<li>{r}</li>' for r in ai["risks"])

        deal_blocks += f"""
        <div style="background:#0d1117; border:1px solid #21262d; border-radius:12px; padding:28px; margin-bottom:24px;">

          <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:20px;">
            <div>
              <div style="color:#58a6ff; font-size:11px; font-weight:700; letter-spacing:2px; text-transform:uppercase; margin-bottom:6px;">DEAL #{i:02d}</div>
              <div style="color:#e6edf3; font-size:18px; font-weight:700; margin-bottom:4px;">{p['address']}</div>
              <div style="color:#8b949e; font-size:13px;">{p['type']} · {p['land_size']}sqm · {p['bedrooms']} bed · Listed {p['listed_days']} days ago</div>
            </div>
            <div style="text-align:right;">
              <div style="color:{roi_color}; font-size:28px; font-weight:800;">{roi['roi_percent']}%</div>
              <div style="color:#8b949e; font-size:11px; text-transform:uppercase; letter-spacing:1px;">Net ROI</div>
            </div>
          </div>

          <div style="background:#161b22; border-radius:8px; padding:16px; margin-bottom:20px;">
            <div style="color:#58a6ff; font-size:11px; font-weight:700; letter-spacing:2px; margin-bottom:12px;">FINANCIAL MODEL</div>
            <table style="width:100%; border-collapse:collapse;">
              <tr>
                <td style="color:#8b949e; font-size:13px; padding:4px 0;">Buy Price</td>
                <td style="color:#e6edf3; font-size:13px; font-weight:600; text-align:right;">${roi['purchase_price']:,} AUD</td>
              </tr>
              <tr>
                <td style="color:#8b949e; font-size:13px; padding:4px 0;">Development Cost</td>
                <td style="color:#e6edf3; font-size:13px; font-weight:600; text-align:right;">${roi['dev_cost']:,} AUD</td>
              </tr>
              <tr>
                <td style="color:#8b949e; font-size:13px; padding:4px 0;">Total Investment</td>
                <td style="color:#e6edf3; font-size:13px; font-weight:600; text-align:right;">${roi['total_investment']:,} AUD</td>
              </tr>
              <tr>
                <td style="color:#8b949e; font-size:13px; padding:4px 0;">Est. End Sale Value</td>
                <td style="color:#e6edf3; font-size:13px; font-weight:600; text-align:right;">${roi['est_sale_value']:,} AUD</td>
              </tr>
              <tr style="border-top:1px solid #21262d;">
                <td style="color:#8b949e; font-size:13px; padding:8px 0 4px;">Gross Profit</td>
                <td style="color:{roi_color}; font-size:14px; font-weight:700; text-align:right;">${roi['gross_profit']:,} AUD</td>
              </tr>
            </table>
          </div>

          <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-bottom:20px;">
            <div style="background:#161b22; border-radius:8px; padding:14px;">
              <div style="color:#8b949e; font-size:11px; text-transform:uppercase; letter-spacing:1px; margin-bottom:6px;">Strategy</div>
              <div style="color:#e6edf3; font-size:13px; font-weight:600;">🏗️ {strategy}</div>
            </div>
            <div style="background:#161b22; border-radius:8px; padding:14px;">
              <div style="color:#8b949e; font-size:11px; text-transform:uppercase; letter-spacing:1px; margin-bottom:6px;">Zoning</div>
              <div style="color:#e6edf3; font-size:13px; font-weight:600;">{zoning['zoning']}</div>
            </div>
            <div style="background:#161b22; border-radius:8px; padding:14px;">
              <div style="color:#8b949e; font-size:11px; text-transform:uppercase; letter-spacing:1px; margin-bottom:6px;">Zoning Risk</div>
              <div style="color:{'#00c896' if 'Low' in zoning['zoning_risk'] else '#f85149'}; font-size:13px; font-weight:600;">{zoning['zoning_risk']}</div>
            </div>
            <div style="background:#161b22; border-radius:8px; padding:14px;">
              <div style="color:#8b949e; font-size:11px; text-transform:uppercase; letter-spacing:1px; margin-bottom:6px;">AI Confidence</div>
              <div style="color:{confidence_color}; font-size:13px; font-weight:700;">{ai['confidence_score']}/10</div>
            </div>
          </div>

          <div style="background:#161b22; border-left:3px solid #58a6ff; border-radius:0 8px 8px 0; padding:16px; margin-bottom:16px;">
            <div style="color:#58a6ff; font-size:11px; font-weight:700; letter-spacing:2px; margin-bottom:8px;">AI SUMMARY</div>
            <div style="color:#e6edf3; font-size:14px; line-height:1.6;">{ai['summary']}</div>
          </div>

          <div style="background:#161b22; border-left:3px solid #f0a500; border-radius:0 8px 8px 0; padding:16px; margin-bottom:16px;">
            <div style="color:#f0a500; font-size:11px; font-weight:700; letter-spacing:2px; margin-bottom:8px;">ANALYST NOTE</div>
            <div style="color:#e6edf3; font-size:13px; line-height:1.6;">💡 {ai['analyst_note']}</div>
          </div>

          <div style="background:#161b22; border-radius:8px; padding:14px;">
            <div style="color:#f85149; font-size:11px; font-weight:700; letter-spacing:2px; margin-bottom:8px;">KEY RISKS</div>
            <ul style="color:#8b949e; font-size:13px; margin:0; padding-left:18px; line-height:1.8;">
              {risks_html}
            </ul>
          </div>

        </div>
        """

    html = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Property Investment Digest — {date_str}</title>
</head>
<body style="margin:0; padding:0; background:#010409; font-family:'Segoe UI', Helvetica, Arial, sans-serif;">

  <div style="max-width:680px; margin:0 auto; padding:32px 16px;">

    <!-- Header -->
    <div style="margin-bottom:32px;">
      <div style="color:#58a6ff; font-size:11px; font-weight:700; letter-spacing:3px; text-transform:uppercase; margin-bottom:8px;">AUTONOMOUS PROPERTY AGENT</div>
      <h1 style="color:#e6edf3; font-size:26px; font-weight:800; margin:0 0 6px;">Daily Investment Digest</h1>
      <div style="color:#8b949e; font-size:14px;">{date_str} · ROI Threshold: 15% · Focus: Sydney & NSW</div>
    </div>

    <!-- Summary Bar -->
    <div style="background:#161b22; border:1px solid #21262d; border-radius:12px; padding:20px; margin-bottom:28px; display:flex; gap:24px;">
      <div style="flex:1; text-align:center;">
        <div style="color:#e6edf3; font-size:28px; font-weight:800;">{deal_count}</div>
        <div style="color:#8b949e; font-size:12px; text-transform:uppercase; letter-spacing:1px;">Qualifying Deals</div>
      </div>
      <div style="flex:1; text-align:center; border-left:1px solid #21262d;">
        <div style="color:#00c896; font-size:28px; font-weight:800;">{max([d['roi']['roi_percent'] for d in deals], default=0)}%</div>
        <div style="color:#8b949e; font-size:12px; text-transform:uppercase; letter-spacing:1px;">Best ROI Today</div>
      </div>
      <div style="flex:1; text-align:center; border-left:1px solid #21262d;">
        <div style="color:#58a6ff; font-size:28px; font-weight:800;">${min([d['roi']['purchase_price'] for d in deals], default=0) // 1000}K</div>
        <div style="color:#8b949e; font-size:12px; text-transform:uppercase; letter-spacing:1px;">Lowest Entry</div>
      </div>
    </div>

    <!-- Deal Cards -->
    {deal_blocks}

    <!-- Footer -->
    <div style="border-top:1px solid #21262d; padding-top:20px; margin-top:8px;">
      <div style="color:#484f58; font-size:12px; text-align:center; line-height:1.6;">
        Generated by Autonomous Property Investment Agent · Python + Groq AI<br>
        Data sourced from comparable sales · Zoning via NSW Planning Rules<br>
        ⚠️ This is AI-generated analysis. Always conduct independent due diligence.
      </div>
    </div>

  </div>
</body>
</html>"""

    return html


def save_report(html: str, filename: str = None) -> str:
    if not filename:
        filename = f"digest_{datetime.now().strftime('%Y%m%d')}.html"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)
    return filename
