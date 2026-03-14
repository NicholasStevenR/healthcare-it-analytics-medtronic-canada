# Project 2: CRT Optimisation Time & Remote Cardiac Monitoring Analytics

**Author:** Nicholas Steven | github.com/nicholasstevenr
**Tools:** R (ggplot2, qicharts2), Minitab Statistical Software, Tableau
**Domain:** Cardiac Rhythm Management | Remote Monitoring | Health Technology Assessment

## Business Context

Cardiac resynchronisation therapy (CRT) devices represent a cornerstone of heart failure management in Medtronic's cardiac rhythm management (CRM) portfolio. Timely post-implant optimisation—typically completed within 4–6 weeks—is clinically critical for ejection fraction recovery and mortality reduction. Furthermore, remote cardiac monitoring integration via the CareLink Network enables real-time alert detection and expedited clinical triage, reducing 48-hour response delays and improving patient outcomes.

This analytics project tracked 24 consecutive months of CRT implant-to-optimisation time (mean = 28.4 days) and remote cardiac alert response performance (84.4% 48-hour response rate) across a Canadian device centre network (n=600 CRT patients, 78% on CareLink remote monitoring). The objective was to quantify operational and clinical factors driving optimisation delays and alert response variability, informing clinical pathway redesign, remote monitoring adoption ROI, and CADTH health technology assessment submissions.

## Analytic Approach

**XmR Chart: CRT Implant-to-Optimisation Time (Days)**
Tracked monthly mean optimisation completion time (X-bar = 28.4 days, 95% CI: 12.0–44.8 days) using individuals and moving range control limits over 24 months. Three out-of-control events identified:

- **Month 5 (Above UCL, +16.4 days):** COVID-19 cardiac device clinic suspension and resource reallocation to ICU support extended routine CRT optimisation scheduling windows. Elective cardiology appointments were cancelled or deferred; optimisation completion shifted from 4–6 weeks to 8–10 weeks. Post-pandemic recovery required 12-week operational restructuring and virtual optimisation protocol development.

- **Month 14 (Below LCL, −12.2 days):** CareLink Network remote monitoring platform deployment coupled with automated CRT optimisation protocol (systematic device parameter recommendations via AI-driven analysis) accelerated optimisation workflows. Cardiologists could initiate device programming remotely; in-person clinic dependency decreased. Mean optimisation time compressed from 28 days to 16 days with sustained improvement.

- **Month 22 (Above UCL, +12.4 days):** Respiratory surge and cardiology workforce redeployment to acute care services reduced elective CRT clinic capacity. Organisational strain mirrored Month 5 COVID patterns but with smaller magnitude (supply continuity and remote monitoring offset severity). Corrective hiring and clinic hybrid-scheduling resolved delays within 6 weeks.

**p-Chart: Remote Cardiac Alert 48-Hour Response Rate (%)**
Tracked monthly alert response timeliness (p-bar = 84.4%, n=600 patients, binomial tracking of alarms meeting 48-hour clinical review standard) with control limits over 24 months. Three out-of-control events identified:

- **Month 6 (Below LCL, −12.0 percentage points):** COVID-19 alert management backlog and cardiac clinic suspension created delayed triage workflows. Remote monitoring system generated alerts; clinical review queues extended beyond 48 hours. Alerts related to haemodynamic deterioration (pulmonary congestion, rapid ventricular rate) were not triaged within guideline timeframes, elevating acute decompensation risk.

- **Month 15 (Above UCL, +10.0 percentage points):** CareLink AI triage algorithm implementation and dedicated remote monitoring nurse specialist team deployment improved alert routing and prioritisation. High-acuity alerts (arrhythmia, device pacing abnormality) were automatically escalated; clinical response times decreased. Sustained 94.4% response rate exceeded pre-pandemic baseline.

- **Month 23 (Below LCL, −10.8 percentage points):** Winter acute care surge and competing cardiology staffing demands reduced remote monitoring team availability. Alert backlog re-emerged; response timeliness declined to 73.6%. Process root-cause analysis identified resource underestimation; team expansion planned for subsequent winter cycle.

## Key Findings

| Metric | Baseline | Peak | Nadir | Primary Driver | Impact |
|--------|----------|------|-------|-----------------|--------|
| **Optimisation Time (Days)** | 28.4 | 44.8 (M5, M22) | 16.2 (M14) | Clinic capacity; remote protocols | ±12–16 days |
| **Alert Response Rate (48h)** | 84.4% | 94.4% (M15) | 72.4% (M6, M23) | Staffing; AI triage automation | ±10–12 percentage points |
| **Months to Return to Baseline** | — | 8–12 (M5) | 4–6 (M14) | Organisational scaling | Varies by driver |
| **CareLink Adoption (Active Users)** | 78% | 92% (M14+) | 66% (M5) | Platform engagement; training | +14–26 percentage points |

## Relevance to Medtronic Canada

This project directly demonstrates the operational and clinical value of CareLink Network remote monitoring integration and CRT workflow optimisation in the Canadian healthcare context. Findings provide quantitative evidence for CADTH health technology assessment submissions, supporting reimbursement justification and payer negotiations for remote monitoring adoption. Results inform CareLink product roadmap prioritisation (e.g., AI alert triage, mobile clinician applications), cardiac centre network partnership development, and evidence-based recommendations for provincial healthcare system optimization. The work aligns with Canadian Cardiovascular Society guidelines emphasizing remote monitoring for HF and arrhythmia management.
