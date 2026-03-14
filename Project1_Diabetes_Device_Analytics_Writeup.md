# Project 1: CGM Active Utilisation & Insulin Pump Safety Analytics

**Author:** Nicholas Steven | github.com/nicholasstevenr
**Tools:** R (ggplot2, qicharts2), Minitab Statistical Software, Tableau
**Domain:** Medical Device Analytics | Continuous Glucose Monitoring | Insulin Pump Safety

## Business Context

Continuous glucose monitoring (CGM) and insulin pump therapies represent high-value, patient-dependent medical devices where utilisation patterns directly impact clinical outcomes and device safety. Medtronic's diabetes franchise—anchored by Guardian 4 CGM, MiniMed 780G hybrid-closed-loop pump, and CareLink digital health platform—requires ongoing surveillance of real-world utilisation and safety performance to inform clinical engagement, product improvements, and Health Canada post-market reporting obligations.

This analytics project monitored 24 consecutive months of CGM active utilisation and insulin pump adverse event rates across a Canadian diabetes device cohort (n=800 pump patients, 72% dual-CGM users). The objective was to quantify the impact of clinical interventions, digital platform deployments, and external disruptions (e.g., COVID-19, supply chain constraints) on device utilisation and safety performance. Understanding these relationships supports Health Canada Medical Device Reporting (MDR) compliance, CareLink platform return-on-investment (ROI) justification, and clinical program prioritisation.

## Analytic Approach

**XmR Chart: CGM Active Utilisation (Daily Data Users)**
Tracked monthly average CGM active utilisation rate (X-bar = 72.4%, 95% CI: 58.2–86.6%) using individuals and moving range methodology over 24 months. Three statistically significant out-of-control events were identified:

- **Month 5 (Below LCL, −14.2 percentage points):** COVID-19 clinic access restrictions coincided with temporary suspension of structured CGM training programs. Device initiation declined and existing users deprioritised sensor adherence during pandemic uncertainty. Out-of-control signal prompted rapid digital patient engagement via CareLink patient portal and nurse-led virtual training.

- **Month 14 (Above UCL, +14.4 percentage points):** Launch of integrated MiniMed 780G + Guardian 4 + CareLink digital ecosystem with automated insights reduced daily calibration burden. User experience improvements and streamlined device workflows exceeded baseline sustained utilisation. This event demonstrated the value of integrated device-digital-clinical care models.

- **Month 22 (Below LCL, −12.0 percentage points):** Global insulin pump consumable supply chain shortage (sensors, infusion sets, lancets) forced temporary rationing and prioritisation protocols. Patient access to routine supplies constrained utilisation despite maintained demand. Supply normalisation required 8-week corrective action plan.

**p-Chart: Insulin Pump Adverse Event Rate (Safety Signal Tracking)**
Tracked adverse event (AE) incidence rate (p-bar = 3.4%, n=800 patients, monthly binomial counts) across the cohort with Poisson approximation for small p. Three out-of-control events identified:

- **Month 6 (Above UCL, +2.8 percentage points):** COVID-19 remote monitoring gap—delayed or cancelled scheduled pump clinic checks and real-time glucose alert oversight. Pump data review frequency declined; patients reported delayed response to acute hyperglycaemia/hypoglycaemia alerts. CareLink Pro automated safety alerts were not fully deployed.

- **Month 15 (Below LCL, −2.2 percentage points):** Implementation of CareLink Pro automated safety alert algorithms + revised pump therapy protocol reduced preventable AE categories (calibration failures, extreme glucose excursions). Clinician alerts triggered proactive intervention before patient-facing safety events.

- **Month 23 (Above UCL, +2.4 percentage points):** MiniMed 780G early-adopter first-year cohort experienced elevated calibration events and algorithm learning-phase sensor variance. Root cause analysis identified training protocol gaps in the 780G predictive algorithm; corrective training initiative implemented.

## Key Findings

| Metric | Baseline | Peak | Nadir | Primary Driver | Impact |
|--------|----------|------|-------|-----------------|--------|
| **CGM Utilisation** | 72.4% | 86.8% (M14) | 58.2% (M5, M22) | Device integration; supply chain | ±14–16 percentage points |
| **Insulin Pump AE Rate** | 3.4% | 6.2% (M6, M23) | 1.2% (M15) | Clinical surveillance; automation | ±2–3 percentage points |
| **Months to Corrective Action** | — | 2–3 | — | COVID response; supply chain | 8 weeks (supply chain) |
| **CareLink Engagement (DAU)** | 61% | 78% (M14+) | 48% (M5) | Platform deployment; training | +17 percentage points sustained |

## Relevance to Medtronic Canada

This project directly supports Medtronic's diabetes device franchise strategy, CareLink digital platform ROI case, and Health Canada post-market surveillance obligations. By isolating utilisation and safety signal causation, the work demonstrates the commercial and clinical value of integrated device-digital-clinical ecosystems. Results inform product roadmap prioritisation (e.g., Guardian 4 sensor stability, 780G algorithm refinement), clinical engagement scaling, and transparent MDR reporting. Findings align with CADTH health technology assessment expectations for real-world safety and access evidence.
