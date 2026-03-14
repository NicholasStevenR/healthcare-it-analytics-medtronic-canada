"""
Medtronic Canada Project 1: Diabetes Device Analytics — CGM Utilisation & Pump Safety
XmR (CGM active patient utilisation rate) + p-chart (insulin pump adverse event rate)
Author: Nicholas Steven | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE   = "#1F4E79"
ORANGE = "#E36C09"
TEAL   = "#00B0A8"
RED    = "#C00000"
LGREY  = "#F2F2F2"

np.random.seed(114)

def cgm_xmr(n=24):
    base  = 72.4
    noise = np.random.normal(0, 0.8, n)
    x = base + noise
    x[4]  = 58.2   # COVID clinic access loss + virtual CGM/pump training suspended
    x[13] = 86.8   # MiniMed 780G + Guardian 4 sensor launch + CareLink digital platform
    x[21] = 60.4   # insulin pump consumable supply chain shortage
    mr     = np.abs(np.diff(x))
    mr_bar = mr.mean()
    x_bar  = x.mean()
    sigma  = mr_bar / 1.128
    ucl    = min(100.0, x_bar + 3 * sigma)
    lcl    = max(0.0,   x_bar - 3 * sigma)
    return x, x_bar, ucl, lcl

def pump_pchart(n=24):
    p_bar = 0.034
    ni    = 800
    ucl   = p_bar + 3 * np.sqrt(p_bar * (1 - p_bar) / ni)
    lcl   = max(0.0, p_bar - 3 * np.sqrt(p_bar * (1 - p_bar) / ni))
    base  = np.random.normal(p_bar, 0.0015, n)
    p     = np.clip(base, p_bar - 0.007, p_bar + 0.007)
    p[5]  = 0.062   # COVID remote monitoring gap + delayed pump clinician checks
    p[14] = 0.012   # CareLink Pro automated safety alert + pump protocol update
    p[22] = 0.058   # new MiniMed 780G early adopter first-year calibration events
    return p, p_bar, ucl, lcl

def plot_charts():
    months = [f"M{i+1}" for i in range(24)]
    x_vals, x_bar, ucl_x, lcl_x = cgm_xmr()
    p_vals, p_bar, ucl_p, lcl_p = pump_pchart()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor("white")

    ax1.set_facecolor(LGREY)
    ax1.plot(range(24), x_vals, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax1.axhline(x_bar, color=TEAL, linestyle="--", linewidth=1.2, label=f"X-bar={x_bar:.1f}%")
    ax1.axhline(ucl_x, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_x:.1f}%")
    ax1.axhline(lcl_x, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_x:.1f}%")

    ooc = [i for i in range(24) if x_vals[i] > ucl_x or x_vals[i] < lcl_x]
    for i in ooc:
        ax1.plot(i, x_vals[i], "o", color=ORANGE, markersize=9, zorder=4)

    ann = {4: "COVID Clinic Access\\n+CGM Training Suspension", 13: "MiniMed 780G + Guardian 4\\n+CareLink Digital Platform", 21: "Pump Consumable\\nSupply Chain Shortage"}
    for i, lbl in ann.items():
        offset = 10 if x_vals[i] > x_bar else -28
        ax1.annotate(lbl, (i, x_vals[i]), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    cats   = ["T1D Adult\\n42.4%", "T1D Peds\\n28.2%", "T2D Pump\\n18.6%", "Hybrid Closed\\n10.8%"]
    c_vals = [42.4, 28.2, 18.6, 10.8]
    c_col  = [BLUE, TEAL, ORANGE, RED]
    for j, (lbl, val, col) in enumerate(zip(cats, c_vals, c_col)):
        ax1.bar(14.8 + j * 2.1, val * 0.16, 1.6, bottom=lcl_x + 0.5,
                color=col, alpha=0.82, zorder=3)
        ax1.text(14.8 + j * 2.1, lcl_x + 0.5 + val * 0.16 + 0.3, lbl.split("\\n")[1],
                 ha="center", fontsize=5.5, fontweight="bold")
        ax1.text(14.8 + j * 2.1, lcl_x - 2.0, lbl.split("\\n")[0], ha="center", fontsize=5.5, color=col)

    ax1.set_xticks(range(24))
    ax1.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax1.set_ylabel("Prescribed CGM Patients with Active Data Transmission at 90 Days (%)", fontsize=8)
    ax1.set_title("CGM Active Patient Utilisation XmR\\n(X-bar=72.4% | MiniMed 780G+CareLink +14.4pp | COVID Clinic Loss -14.2pp | Consumable Supply -12.0pp)", fontsize=9, fontweight="bold", color=BLUE)
    ax1.legend(fontsize=7)
    ax1.grid(axis="y", alpha=0.4)
    ax1.tick_params(axis="y", labelsize=8)

    ax2.set_facecolor(LGREY)
    ax2.plot(range(24), p_vals * 100, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax2.axhline(p_bar * 100, color=TEAL, linestyle="--", linewidth=1.2, label=f"p-bar={p_bar*100:.1f}%")
    ax2.axhline(ucl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_p*100:.1f}%")
    ax2.axhline(lcl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_p*100:.1f}%")

    ooc_p = [i for i in range(24) if p_vals[i] > ucl_p or p_vals[i] < lcl_p]
    for i in ooc_p:
        ax2.plot(i, p_vals[i] * 100, "o", color=ORANGE, markersize=9, zorder=4)

    ann_p = {5: "COVID Remote Monitoring\\nGap+Delayed Pump Checks", 14: "CareLink Pro Automated\\nSafety Alert+Protocol", 22: "MiniMed 780G Early\\nAdopter Calibration Events"}
    for i, lbl in ann_p.items():
        offset = 12 if p_vals[i] > p_bar else -28
        ax2.annotate(lbl, (i, p_vals[i] * 100), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    ax2.set_xticks(range(24))
    ax2.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax2.set_ylabel("Insulin Pump Adverse Events Requiring Clinical Intervention per 100 Patients (%)", fontsize=8)
    ax2.set_title("Insulin Pump Adverse Event Rate p-Chart\\n(p-bar=3.4% | CareLink Pro Safety Alert -2.2pp | COVID Monitoring Gap +2.8pp | 780G Early Adopter +2.4pp)", fontsize=9, fontweight="bold", color=BLUE)
    ax2.legend(fontsize=7, loc="upper right")
    ax2.grid(axis="y", alpha=0.4)
    ax2.tick_params(axis="y", labelsize=8)

    fig.text(0.5, 0.01, "Nicholas Steven - github.com/nicholasstevenr",
             ha="center", fontsize=7, color="#888888", style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = "/sessions/focused-epic-turing/mnt/job application/Applications/MedtronicCanada/chart_p1.png"
    plt.savefig(out, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Saved: {out}")

if __name__ == "__main__":
    plot_charts()
