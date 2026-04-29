"""
COSCO Shipping Lines Canada -- Trade Compliance & Documentation Quality Analysis
Chart Type: D -- Trade Compliance & Documentation
Seed: 1171 | Run: 29 | Application: 326
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1171)
months = [f"{'JFMAMJJASOND'[i%12]}{['1','2'][(i//12)]}" for i in range(24)]

base_c = 92.6; base_e = 6.0
compliance = [base_c + rng.normal(0, 0.35) + i*0.056 for i in range(24)]
errors = [base_e + rng.normal(0, 0.22) - i*0.023 for i in range(24)]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)

ax1.plot(range(24), compliance, color=TEAL, linewidth=2, marker='o', markersize=3)
ax1.axhline(95, color=NAVY, linestyle='--', linewidth=1, label='95% target')
ax1.fill_between(range(24), compliance, alpha=0.15, color=TEAL)
ax1.set_title("Compliance Rate (%) -- 24 Months", color=NAVY, fontsize=11, fontweight='bold')
ax1.set_ylabel("Compliance Rate (%)", color=SLATE)
ax1.set_xticks(range(0,24,3)); ax1.set_xticklabels([months[i] for i in range(0,24,3)], fontsize=7)
ax1.legend(fontsize=7); ax1.set_ylim(89, 97)
dec_y1 = 11; jun_y2 = 17
ax1.annotate(f"Dec Y1: {compliance[dec_y1]:.1f}%", xy=(dec_y1, compliance[dec_y1]),
    xytext=(dec_y1-3, compliance[dec_y1]-1.2), fontsize=7, color=NAVY,
    arrowprops=dict(arrowstyle='->', color=NAVY, lw=0.8))
ax1.annotate(f"Jun Y2: {compliance[jun_y2]:.1f}%", xy=(jun_y2, compliance[jun_y2]),
    xytext=(jun_y2+1, compliance[jun_y2]+0.6), fontsize=7, color=TEAL,
    arrowprops=dict(arrowstyle='->', color=TEAL, lw=0.8))

ax2.plot(range(24), errors, color=RED, linewidth=2, marker='s', markersize=3)
ax2.fill_between(range(24), errors, alpha=0.15, color=RED)
ax2.set_title("Documentation Error Rate (%) -- 24 Months", color=NAVY, fontsize=11, fontweight='bold')
ax2.set_ylabel("Error Rate (%)", color=SLATE)
ax2.set_xticks(range(0,24,3)); ax2.set_xticklabels([months[i] for i in range(0,24,3)], fontsize=7)
ax2.set_ylim(2, 9)
ax2.annotate(f"Dec Y1: {errors[dec_y1]:.1f}%", xy=(dec_y1, errors[dec_y1]),
    xytext=(dec_y1-3, errors[dec_y1]+0.5), fontsize=7, color=NAVY,
    arrowprops=dict(arrowstyle='->', color=NAVY, lw=0.8))
ax2.annotate(f"Jun Y2: {errors[jun_y2]:.1f}%", xy=(jun_y2, errors[jun_y2]),
    xytext=(jun_y2+1, errors[jun_y2]+0.5), fontsize=7, color=RED,
    arrowprops=dict(arrowstyle='->', color=RED, lw=0.8))

plt.tight_layout(pad=1.2)
out = os.path.join(os.path.dirname(__file__), "chart_p2.png")
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print(f"Saved: {out}")
