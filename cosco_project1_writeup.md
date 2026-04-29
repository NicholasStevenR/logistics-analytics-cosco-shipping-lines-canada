# Shipment Volume Growth & OTD Improvement
**Employer:** COSCO Shipping Lines Canada
**Chart Type:** A -- Shipment Volume & On-Time Delivery
**Seed:** 1170 | **Run:** 29 | **Application #:** 326

## Project Overview
This project models 24 months of shipment volume and on-time delivery (OTD) performance for COSCO Shipping Lines Canada's trans-Pacific container operations. Using Python (NumPy seed 1170, matplotlib), the dual-panel chart tracks volume ramp and OTD performance through seasonal disruption cycles.

## Key Findings
- Shipment volume grew at +2.8 units/month from a base of 490 units, reaching 555 units by month 24
- November Y1 OTD of 92.4% maintained strong performance at 91.5% in November Y2 during peak trans-Pacific season
- OTD dips at months 4-5 and 16-17 linked to seasonal blank sailing programmes and port congestion events
- Python trend model projects stable base OTD of 91.8% supporting COSCO's liner service reliability commitments

## Methodology
- Volume: linear ramp with NumPy-seeded noise overlay (rng = np.random.default_rng(1170))
- OTD: base_otd=91.8%, dual Gaussian dip pattern applied at months 4 and 16 to simulate blank sailing impacts
- 90% OTD threshold line added for SLA benchmarking
- Dual subplot layout (figsize=(11.5, 4), dpi=150, Agg backend)

## Business Impact
Volume forecasting and OTD stability analysis directly applicable to COSCO's Canadian agency operations where schedule reliability tracking and blank sailing management are core service metrics. Seasonal dip identification supports proactive shipper communication and contingency planning for Vancouver and Prince Rupert gateway port rotations.
