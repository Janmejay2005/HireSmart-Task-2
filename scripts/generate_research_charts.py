"""
HireSmart Task 2 - High-Resolution Analytics Visualizations
Generates 300-DPI publication charts for candidate research report:
1. CSAT and NPS by Candidate Cohort
2. Qualitative Thematic Feedback Distribution
3. Pain Points Frequency vs Critical Severity Matrix
4. 6-Stage Journey Emotional Friction Curve
"""

import os
import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Configure writable cache directory for matplotlib
os.environ["MPLCONFIGDIR"] = os.path.abspath("04_Reports/charts")
matplotlib.use("Agg")

os.makedirs("04_Reports/charts", exist_ok=True)

# Styling configuration
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Helvetica"]
plt.rcParams["axes.edgecolor"] = "#cccccc"
plt.rcParams["axes.linewidth"] = 0.8

# Load clean datasets
s3_path = os.path.join("03_Analysis", "cleaned_dataset3_survey_feedback.csv")
s4_path = os.path.join("03_Analysis", "cleaned_dataset4_qualitative_feedback.csv")
df_s3 = pd.read_csv(s3_path)
df_s4 = pd.read_csv(s4_path)

# -------------------------------------------------------------
# CHART 1: CSAT & NPS by Funnel Outcome Cohort
# -------------------------------------------------------------
def plot_csat_nps_cohort():
    cohort_order = ["Rejected_Screening", "Rejected_Interview", "Offer_Declined", "Hired_Early_Exit_90d", "Hired_Active"]
    cohort_labels = ["Screening Rejected", "Interview Rejected", "Offer Declined", "Early Exit (<90d)", "Retained Hires"]
    
    speed_means = []
    feed_means = []
    nps_scores = []
    
    for c in cohort_order:
        grp = df_s3[df_s3["Candidate_Status"] == c]
        speed_means.append(grp["Screening_Speed_Score"].mean())
        feed_means.append(grp["Feedback_Timeliness_Score"].mean())
        promoters = (grp["Net_Promoter_Rating"] >= 9).sum()
        detractors = (grp["Net_Promoter_Rating"] <= 6).sum()
        nps = round(((promoters - detractors) / len(grp)) * 100, 1) if len(grp) > 0 else 0
        nps_scores.append(nps)

    fig, ax1 = plt.subplots(figsize=(10, 5.5), dpi=300)
    x = np.arange(len(cohort_labels))
    width = 0.32

    rects1 = ax1.bar(x - width/2, speed_means, width, label="Screening Speed (1-5)", color="#3b82f6")
    rects2 = ax1.bar(x + width/2, feed_means, width, label="Feedback Timeliness (1-5)", color="#ef4444")

    ax1.set_ylabel("Likert Score (1 - 5)", fontsize=11, fontweight="bold", color="#1f2937")
    ax1.set_ylim(0, 5.5)
    ax1.set_xticks(x)
    ax1.set_xticklabels(cohort_labels, fontsize=10, fontweight="bold")
    ax1.axhline(3.0, color="#9ca3af", linestyle="--", linewidth=1, label="Neutral Baseline (3.0)")

    # Secondary axis for NPS
    ax2 = ax1.twinx()
    ax2.plot(x, nps_scores, color="#8b5cf6", marker="o", linewidth=2.5, markersize=8, label="Net Promoter Score (NPS)")
    ax2.set_ylabel("NPS (-100 to +100)", fontsize=11, fontweight="bold", color="#8b5cf6")
    ax2.set_ylim(-110, 60)
    ax2.axhline(0, color="#8b5cf6", linestyle=":", alpha=0.6)

    # Annotations
    for i, val in enumerate(nps_scores):
        ax2.annotate(f"{val:+.0f}", (x[i], val), textcoords="offset points", xytext=(0, 10 if val < 0 else -15),
                     ha="center", fontsize=9, fontweight="bold", color="#6d28d9")

    plt.title("Candidate Experience Bottleneck: CSAT vs Net Promoter Score by Funnel Outcome", fontsize=12, fontweight="bold", pad=15)
    
    # Combined legend
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", frameon=True)

    plt.tight_layout()
    out_file = os.path.join("04_Reports", "charts", "csat_nps_by_stage.png")
    plt.savefig(out_file)
    plt.close()
    print(f"Generated: {out_file}")

# -------------------------------------------------------------
# CHART 2: Sentiment Theme Distribution
# -------------------------------------------------------------
def plot_sentiment_themes():
    theme_df = df_s4.groupby(["Primary_Theme", "Sentiment_Label"]).size().unstack(fill_value=0)
    theme_totals = theme_df.sum(axis=1).sort_values(ascending=True)
    theme_df = theme_df.loc[theme_totals.index]

    colors = {"Negative": "#ef4444", "Neutral": "#f59e0b", "Positive": "#10b981"}
    available_cols = [c for c in ["Negative", "Neutral", "Positive"] if c in theme_df.columns]
    plot_colors = [colors[c] for c in available_cols]

    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    theme_df[available_cols].plot(kind="barh", stacked=True, color=plot_colors, ax=ax, width=0.65)

    ax.set_xlabel("Feedback Submissions Count (Total N=250)", fontsize=11, fontweight="bold")
    ax.set_ylabel("Primary Feedback Theme", fontsize=11, fontweight="bold")
    ax.set_title("Qualitative Feedback Distribution: Positive vs Negative Themes", fontsize=12, fontweight="bold", pad=15)
    ax.legend(title="Sentiment", frameon=True, loc="lower right")

    for p in ax.patches:
        width = p.get_width()
        if width > 4:
            ax.annotate(f"{int(width)}", (p.get_x() + width/2, p.get_y() + 0.18),
                        ha="center", va="center", color="white", fontweight="bold", fontsize=9)

    plt.tight_layout()
    out_file = os.path.join("04_Reports", "charts", "sentiment_theme_distribution.png")
    plt.savefig(out_file)
    plt.close()
    print(f"Generated: {out_file}")

# -------------------------------------------------------------
# CHART 3: Pain Points Severity vs Volume Matrix
# -------------------------------------------------------------
def plot_pain_points_severity():
    summary = []
    for theme, grp in df_s4.groupby("Primary_Theme"):
        crit_count = (grp["Severity_Rating"] == "Critical").sum()
        high_count = (grp["Severity_Rating"] == "High").sum()
        total = len(grp)
        crit_pct = (crit_count / total) * 100
        summary.append({"Theme": theme, "Total": total, "Critical_Pct": crit_pct, "Critical_Count": crit_count + high_count})
    
    df_plot = pd.DataFrame(summary).sort_values("Total", ascending=False)

    fig, ax = plt.subplots(figsize=(9, 5), dpi=300)
    scatter = ax.scatter(df_plot["Total"], df_plot["Critical_Pct"], s=df_plot["Critical_Count"]*25 + 100,
                         c=df_plot["Critical_Pct"], cmap="YlOrRd", edgecolors="#333333", alpha=0.85, linewidth=1.5)

    for _, row in df_plot.iterrows():
        short_label = row["Theme"].split("&")[0].strip()
        ax.annotate(f"{short_label}\n(N={row['Total']})", (row["Total"], row["Critical_Pct"]),
                    textcoords="offset points", xytext=(0, 10), ha="center", fontsize=8.5, fontweight="bold")

    ax.set_xlabel("Total Qualitative Feedback Mentions", fontsize=11, fontweight="bold")
    ax.set_ylabel("Critical Severity Ratio (% of Mentions)", fontsize=11, fontweight="bold")
    ax.set_ylim(-5, 115)
    ax.set_xlim(5, 75)
    ax.axhline(50, color="#ef4444", linestyle="--", alpha=0.7, label="Critical Alarm Threshold (50%)")

    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label("Critical Severity %", fontsize=10, fontweight="bold")

    plt.title("Pain Point Priority Matrix: Feedback Volume vs Severity Concentration", fontsize=12, fontweight="bold", pad=15)
    ax.legend(loc="upper left", frameon=True)

    plt.tight_layout()
    out_file = os.path.join("04_Reports", "charts", "pain_points_frequency_impact.png")
    plt.savefig(out_file)
    plt.close()
    print(f"Generated: {out_file}")

# -------------------------------------------------------------
# CHART 4: 6-Stage Journey Emotional Friction Curve
# -------------------------------------------------------------
def plot_journey_friction_curve():
    stages = [
        "1. Sourcing\n& Apply",
        "2. Resume\nScreening",
        "3. Technical\nInterview",
        "4. Offer &\nNegotiation",
        "5. Pre-board\n& Day 1",
        "6. 30-90 Day\nIntegration"
    ]
    # Sentiment valence (-5 to +5)
    valence = [2.0, -4.0, -1.0, -3.0, -3.0, -2.0]
    stage_durations = [1.5, 16.5, 14.0, 9.5, 14.0, 90.0]

    fig, ax = plt.subplots(figsize=(11, 5.5), dpi=300)
    x = np.arange(len(stages))

    # Fill positive vs negative zones
    ax.axhline(0, color="#374151", linewidth=1.2)
    ax.fill_between(x, valence, 0, where=(np.array(valence) < 0), color="#fee2e2", alpha=0.6, label="Friction Zone")
    ax.fill_between(x, valence, 0, where=(np.array(valence) >= 0), color="#dcfce7", alpha=0.6, label="Positive Engagement")

    ax.plot(x, valence, color="#dc2626", marker="s", markersize=10, linewidth=3, label="Candidate Sentiment Valence")

    for i, txt in enumerate(valence):
        offset = 12 if txt >= 0 else -18
        ax.annotate(f"{txt:+.1f}\n({stage_durations[i]}d)", (x[i], txt), textcoords="offset points",
                    xytext=(0, offset), ha="center", fontsize=9, fontweight="bold",
                    color="#b91c1c" if txt < 0 else "#15803d")

    ax.set_xticks(x)
    ax.set_xticklabels(stages, fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Emotional Valence (-5 Negative to +5 Positive)", fontsize=11, fontweight="bold")
    ax.set_ylim(-5.5, 4.5)
    ax.set_title("Hiring & Onboarding Journey: Candidate Emotional Valence & Friction Hotspots", fontsize=12, fontweight="bold", pad=15)
    ax.legend(loc="upper right", frameon=True)

    plt.tight_layout()
    out_file = os.path.join("04_Reports", "charts", "journey_dropoff_friction_curve.png")
    plt.savefig(out_file)
    plt.close()
    print(f"Generated: {out_file}")

if __name__ == "__main__":
    plot_csat_nps_cohort()
    plot_sentiment_themes()
    plot_pain_points_severity()
    plot_journey_friction_curve()
    print("All 4 research charts successfully compiled and exported.")
