"""
Medtronic Canada Project 2: Cardiac Device Analytics — CRT Optimisation & Remote Monitoring
XmR (CRT implant-to-optimisation time, days) + p-chart (remote cardiac alert response within 48h)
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

np.random.seed(115)

def crt_xmr(n=24):
    base  = 28.4
    noise = np.random.normal(0, 0.6, n)
    x = base + noise
    x[4]  = 44.8   # COVID cardiac device clinic suspension
    x[13] = 16.2   # Medtronic CareLink Network + automated device optimisation protocol
    x[21] = 40.8   # respiratory surge cardiology redeployment to acute care
    mr     = np.abs(np.diff(x))
    mr_bar = mr.mean()
    x_bar  = x.mean()
    sigma  = mr_bar / 1.128
    ucl    = x_bar + 3 * sigma
    lcl    = max(0.0, x_bar - 3 * sigma)
    return x, x_bar, ucl, lcl

def alert_pchart(n=24):
    p_bar = 0.844
    ni    = 600
    ucl   = min(1.0, p_bar + 3 * np.sqrt(p_bar * (1 - p_bar) / ni))
    lcl   = max(0.0, p_bar - 3 * np.sqrt(p_bar * (1 - p_bar) / ni))
    base  = np.random.normal(p_bar, 0.004, n)
    p     = np.clip(base, p_bar - 0.016, p_bar + 0.016)
    p[5]  = 0.724   # COVID cardiac clinic suspension + remote alert backlog
    p[14] = 0.944   # CareLink AI triage + dedicated remote monitoring team
    p[22] = 0.736   # winter respiratory surge cardiology staffing pressure
    return p, p_bar, ucl, lcl

def plot_charts():
    months = [f"M{i+1}" for i in range(24)]
    x_vals, x_bar, ucl_x, lcl_x = crt_xmr()
    p_vals, p_bar, ucl_p, lcl_p = alert_pchart()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor("white")

    ax1.set_facecolor(LGREY)
    ax1.plot(range(24), x_vals, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax1.axhline(x_bar, color=TEAL, linestyle="--", linewidth=1.2, label=f"X-bar={x_bar:.1f}d")
    ax1.axhline(ucl_x, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_x:.1f}d")
    ax1.axhline(lcl_x, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_x:.1f}d")

    ooc = [i for i in range(24) if x_vals[i] > ucl_x or x_vals[i] < lcl_x]
    for i in ooc:
        ax1.plot(i, x_vals[i], "o", color=ORANGE, markersize=9, zorder=4)

    ann = {4: "COVID Cardiac Device\\nClinic Suspension", 13: "CareLink Network\\n+Automated CRT Optimisation", 21: "Resp Surge Cardiology\\nRedeployment"}
    for i, lbl in ann.items():
        offset = 10 if x_vals[i] > x_bar else -28
        ax1.annotate(lbl, (i, x_vals[i]), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    cats   = ["CRT-D\\n48.4%", "CRT-P\\n28.2%", "ICD Only\\n14.6%", "PPM\\n8.8%"]
    c_vals = [48.4, 28.2, 14.6, 8.8]
    c_col  = [BLUE, TEAL, ORANGE, RED]
    for j, (lbl, val, col) in enumerate(zip(cats, c_vals, c_col)):
        ax1.bar(14.8 + j * 2.1, val * 0.08, 1.6, bottom=lcl_x + 0.2,
                color=col, alpha=0.82, zorder=3)
        ax1.text(14.8 + j * 2.1, lcl_x + 0.2 + val * 0.08 + 0.2, lbl.split("\\n")[1],
                 ha="center", fontsize=5.5, fontweight="bold")
        ax1.text(14.8 + j * 2.1, lcl_x - 1.0, lbl.split("\\n")[0], ha="center", fontsize=5.5, color=col)

    ax1.set_xticks(range(24))
    ax1.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax1.set_ylabel("Days from CRT Implantation to First Device Optimisation Appointment", fontsize=8)
    ax1.set_title("CRT Implant-to-Optimisation Time XmR\\n(X-bar=28.4d | CareLink+Auto Optimisation -12.2d | COVID Clinic Suspension +16.4d | Resp Surge +12.4d)", fontsize=9, fontweight="bold", color=BLUE)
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

    ann_p = {5: "COVID Cardiac Clinic\\nSuspension+Alert Backlog", 14: "CareLink AI Triage\\n+Dedicated Remote Team", 22: "Winter Surge Cardiology\\nStaffing Pressure"}
    for i, lbl in ann_p.items():
        offset = 12 if p_vals[i] > p_bar else -28
        ax2.annotate(lbl, (i, p_vals[i] * 100), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    ax2.set_xticks(range(24))
    ax2.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax2.set_ylabel("Remote Cardiac Device Alerts Actioned Within 48 Hours (%)", fontsize=8)
    ax2.set_title("Remote Cardiac Alert Response Rate p-Chart\\n(p-bar=84.4% | CareLink AI Triage +10.0pp | COVID Clinic Alert Backlog -12.0pp | Winter Surge -10.8pp)", fontsize=9, fontweight="bold", color=BLUE)
    ax2.legend(fontsize=7, loc="lower right")
    ax2.grid(axis="y", alpha=0.4)
    ax2.tick_params(axis="y", labelsize=8)

    fig.text(0.5, 0.01, "Nicholas Steven - github.com/nicholasstevenr",
             ha="center", fontsize=7, color="#888888", style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = "/sessions/focused-epic-turing/mnt/job application/Applications/MedtronicCanada/chart_p2.png"
    plt.savefig(out, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Saved: {out}")

if __name__ == "__main__":
    plot_charts()
