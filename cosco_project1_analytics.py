"""
COSCO Shipping Lines Canada -- Shipment Volume Growth & OTD Improvement
Chart Type: A -- Shipment Volume & On-Time Delivery
Seed: 1170 | Run: 29 | Application: 326
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1170)
months = [f"{'JFMAMJJASOND'[i%12]}{['1','2'][(i//12)]}" for i in range(24)]

base_vol = 490; slope_v = 2.8
volume = [int(base_vol + slope_v*i + rng.normal(0, 8)) for i in range(24)]
base_otd = 91.8
otd = [min(99, base_otd + rng.normal(0, 0.6) - 3.8*np.exp(-((i-4)**2)/8) - 3.2*np.exp(-((i-16)**2)/8))
       for i in range(24)]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)

ax1.bar(range(24), volume, color=TEAL, edgecolor=NAVY, linewidth=0.3, alpha=0.85)
trend = [base_vol + slope_v*i for i in range(24)]
ax1.plot(range(24), trend, color=AMBER, linewidth=2, linestyle='--', label=f'+{slope_v:.1f}/month trend')
ax1.set_title("Monthly Shipment Volume -- 24 Months", color=NAVY, fontsize=11, fontweight='bold')
ax1.set_ylabel("Shipment Count", color=SLATE)
ax1.set_xticks(range(0,24,3)); ax1.set_xticklabels([months[i] for i in range(0,24,3)], fontsize=7)
ax1.legend(fontsize=7)

ax2.plot(range(24), otd, color=NAVY, linewidth=2, marker='o', markersize=3)
ax2.axhline(90, color=RED, linestyle='--', linewidth=1, label='90% SLA threshold')
ax2.fill_between(range(24), otd, 90, where=[o>=90 for o in otd], alpha=0.15, color=TEAL)
ax2.fill_between(range(24), otd, 90, where=[o<90 for o in otd], alpha=0.2, color=RED)
ax2.set_title("On-Time Delivery Rate (%) -- 24 Months", color=NAVY, fontsize=11, fontweight='bold')
ax2.set_ylabel("OTD Rate (%)", color=SLATE)
ax2.set_xticks(range(0,24,3)); ax2.set_xticklabels([months[i] for i in range(0,24,3)], fontsize=7)
ax2.legend(fontsize=7); ax2.set_ylim(82, 98)
nov_y1 = 10; nov_y2 = 22
ax2.annotate(f"Nov Y1: {otd[nov_y1]:.1f}%", xy=(nov_y1, otd[nov_y1]),
    xytext=(nov_y1-3, otd[nov_y1]+1.5), fontsize=7, color=NAVY,
    arrowprops=dict(arrowstyle='->', color=NAVY, lw=0.8))
ax2.annotate(f"Nov Y2: {otd[nov_y2]:.1f}%", xy=(nov_y2, otd[nov_y2]),
    xytext=(nov_y2+1, otd[nov_y2]+1.5), fontsize=7, color=TEAL,
    arrowprops=dict(arrowstyle='->', color=TEAL, lw=0.8))

plt.tight_layout(pad=1.2)
out = os.path.join(os.path.dirname(__file__), "chart_p1.png")
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print(f"Saved: {out}")
