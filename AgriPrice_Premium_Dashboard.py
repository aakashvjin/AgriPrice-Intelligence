"""Create a premium, LinkedIn-ready AgriPrice Intelligence dashboard."""

from pathlib import Path
import calendar

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter


DATA_FILE = Path(__file__).resolve().parent / "data" / "AgriPrice_Intelligence.xlsx"
# In a Jupyter notebook, __file__ is not defined. Save to the notebook's
# current working directory instead.
OUTPUT_FILE = Path.cwd() / "AgriPrice_LinkedIn_Premium.png"

df = pd.read_excel(DATA_FILE)
df["Date"] = pd.to_datetime(df["Date"])
df["Year"] = df["Date"].dt.year
df["_month"] = df["Date"].dt.month

rename = {
    "Estimated_Market_Gap_INR_Quintal": "Market Gap",
    "Estimated_Farmer_Production_Cost_INR_Quintal": "Production Cost",
    "Estimated_Farmer_Profit_INR_Quintal": "Farmer Profit",
    "Estimated_Net_Farmer_Revenue_INR_Quintal": "Farmer Revenue",
    "Price_Spread_INR_Quintal": "Price Spread",
}
df = df.rename(columns={k: v for k, v in rename.items() if k in df.columns})

# Premium field-report palette
BG = "#0B1420"
PANEL = "#121F2C"
PANEL_ALT = "#162634"
EDGE = "#263746"
TEXT = "#F4F0E7"
MUTED = "#9AAAB7"
JADE = "#58C6AA"
GOLD = "#D7B46A"
SLATE = "#71879B"
CORAL = "#D9806B"
LILAC = "#9D91C7"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.weight": "bold",
    "font.size": 10,
    "axes.titleweight": "bold",
    "axes.labelweight": "bold",
    "savefig.facecolor": BG,
})

fig = plt.figure(figsize=(20, 11.25), facecolor=BG)
fig.subplots_adjust(left=0.035, right=0.965, bottom=0.065, top=0.70)

# Header
fig.text(0.5, 0.947, "AGRI PRICE INTELLIGENCE", color=TEXT,
         fontsize=29, fontweight="bold", ha="center")
fig.text(0.5, 0.902, "FIELD TO MARKET  ·  PRICE ANALYTICS", color=JADE,
         fontsize=10, fontweight="bold", ha="center",
         fontstretch="expanded")
fig.add_artist(plt.Line2D(
    [0.465, 0.535], [0.878, 0.878], transform=fig.transFigure,
    color=JADE, linewidth=2.4, solid_capstyle="round"
))
fig.text(0.955, 0.947, "AGRICULTURE  •  INDIA", color=MUTED,
         fontsize=9, ha="right", fontweight="bold")
years = sorted(df["Year"].dropna().unique())
coverage = f"{int(years[0])} — {int(years[-1])}" if years else "DATE COVERAGE"
fig.text(0.955, 0.910, f"DATA COVERAGE  /  {coverage}", color=MUTED,
         fontsize=8, ha="right")

# KPI cards
state_profit = df.groupby("State")["Farmer Profit"].mean().dropna()
best_state = state_profit.idxmax()
best_state_value = state_profit.loc[best_state]
kpis = [
    ("RECORDS ANALYZED", f"{len(df):,}", "PRICE OBSERVATIONS", JADE),
    ("STATES COVERED", f"{df['State'].nunique():,}", "REGIONAL VIEW", GOLD),
    ("COMMODITIES", f"{df['Commodity'].nunique():,}", "MARKET BASKET", LILAC),
    ("TOP PROFIT STATE", str(best_state), f"₹{best_state_value:,.2f} / QUINTAL", CORAL),
]
for i, (label, value, note, accent) in enumerate(kpis):
    x = 0.035 + i * 0.235
    card = FancyBboxPatch(
        (x, 0.765), 0.225, 0.095,
        boxstyle="round,pad=0.009,rounding_size=0.012",
        transform=fig.transFigure,
        facecolor=PANEL,
        edgecolor=EDGE,
        linewidth=0.9,
    )
    fig.add_artist(card)
    fig.add_artist(plt.Line2D(
        [x + 0.014, x + 0.014], [0.783, 0.842],
        transform=fig.transFigure, color=accent, linewidth=2.5,
        solid_capstyle="round"
    ))
    fig.text(x + 0.026, 0.836, label, color=MUTED, fontsize=9,
             fontweight="bold")
    fig.text(x + 0.026, 0.795, value, color=TEXT, fontsize=20,
             fontweight="bold")
    fig.text(x + 0.207, 0.800, note, color=accent, fontsize=7.5,
             ha="right", fontweight="bold")

gs = fig.add_gridspec(2, 3, hspace=0.34, wspace=0.12)
axes = [fig.add_subplot(gs[r, c]) for r in range(2) for c in range(3)]

def style(ax, grid_axis="x"):
    ax.set_facecolor(PANEL)
    ax.patch.set_edgecolor(EDGE)
    ax.patch.set_linewidth(0.8)
    ax.tick_params(colors=MUTED, labelsize=9, length=0, pad=5)
    if grid_axis:
        ax.grid(axis=grid_axis, color=EDGE, linestyle=(0, (2, 4)),
                linewidth=0.65, alpha=0.9)
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_visible(False)

def heading(ax, number, title, unit=""):
    ax.set_title(f"{number}   {title.upper()}", loc="left", color=TEXT,
                 fontsize=12, fontweight="bold", pad=11)
    if unit:
        ax.text(0.99, 1.075, unit.upper(), transform=ax.transAxes,
                color=MUTED, fontsize=8, fontweight="bold", ha="right", va="bottom")

def value_labels(ax, bars, values, fmt="₹{:,.0f}"):
    for bar, value in zip(bars, values):
        ax.text(value, bar.get_y() + bar.get_height() / 2,
                "  " + fmt.format(value), va="center", color=TEXT,
                fontsize=9, fontweight="bold")

# 01 — State profit ranking
ax = axes[0]
style(ax)
state_plot = state_profit.sort_values().tail(10)
state_colors = [JADE if s == state_plot.idxmax() else SLATE
                for s in state_plot.index]
bars = ax.barh(state_plot.index, state_plot.values, color=state_colors,
               height=0.58, zorder=3)
ax.invert_yaxis()
ax.set_xlim(0, state_plot.max() * 1.30)
ax.set_xlabel("AVG. FARMER PROFIT  /  ₹ PER QUINTAL", color=MUTED,
              fontsize=8.5, labelpad=7, fontweight="bold")
heading(ax, "01", "Profit by state", "Top 10 · Average")
value_labels(ax, bars, state_plot.values)
ax.tick_params(axis="y", colors=TEXT)

# 02 — Top commodities by average farmer profit
ax = axes[1]
style(ax, grid_axis="x")
commodity_plot = (
    df.groupby("Commodity")["Farmer Profit"].mean().dropna()
    .sort_values(ascending=False).head(8).sort_values()
)
positions = list(range(len(commodity_plot)))
for y, (name, value) in enumerate(commodity_plot.items()):
    color = JADE if value == commodity_plot.max() else SLATE
    ax.hlines(y, 0, value, color=color, linewidth=2.4, zorder=2)
    ax.scatter(value, y, color=color, s=45, edgecolor=PANEL, linewidth=1,
               zorder=3)
    ax.text(value, y, f"  ₹{value:,.0f}", va="center", color=TEXT,
            fontsize=9, fontweight="bold")
ax.set_yticks(positions)
ax.set_yticklabels(commodity_plot.index, color=TEXT, fontsize=9, fontweight="bold")
ax.set_xlim(0, commodity_plot.max() * 1.30)
ax.set_xlabel("AVERAGE FARMER PROFIT  /  ₹ PER QUINTAL", color=MUTED,
              fontsize=8.5, labelpad=7, fontweight="bold")
heading(ax, "02", "Profit by commodity", "Top 8 · Average")

# 03 — Total profit by season
ax = axes[2]
style(ax, grid_axis="y")
season_plot = df.groupby("Season")["Farmer Profit"].sum().dropna().sort_values(ascending=False)
season_colors = [GOLD if s == season_plot.idxmax() else SLATE
                 for s in season_plot.index]
bars = ax.bar(season_plot.index, season_plot.values, color=season_colors,
              width=0.58, edgecolor="none", zorder=3)
ax.set_ylim(0, season_plot.max() * 1.30)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"₹{v/1_000_000:.1f}M"))
ax.set_ylabel("TOTAL FARMER PROFIT", color=MUTED, fontsize=8, labelpad=6,
              fontweight="bold")
ax.tick_params(axis="x", colors=TEXT, labelsize=9)
heading(ax, "03", "Seasonal performance", "Ranked · Total profit")
for bar, value in zip(bars, season_plot.values):
    ax.annotate(f"₹{value:,.0f}",
                (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                xytext=(0, 6), textcoords="offset points",
                ha="center", va="bottom", color=TEXT, fontsize=8.5,
                fontweight="bold")

# 04 — Districts with the largest average market gap
ax = axes[3]
style(ax, grid_axis="x")
district_gap = (
    df.groupby(["District", "State"])["Market Gap"].mean().dropna()
    .sort_values().tail(8)
)
district_labels = [f"{district} · {state}" for district, state in district_gap.index]
district_max = district_gap.idxmax()
positions = list(range(len(district_gap)))
for position, (pair, value) in enumerate(district_gap.items()):
    color = CORAL if pair == district_max else SLATE
    ax.scatter(value, position, s=76 if pair == district_max else 58,
               color=color, edgecolor=PANEL, linewidth=1.2, zorder=3)
    ax.text(value + 2, position, f"₹{value:,.0f}", va="center",
            color=TEXT, fontsize=9, fontweight="bold")
ax.set_yticks(positions)
ax.set_yticklabels(district_labels, color=TEXT, fontsize=8.5, fontweight="bold")
ax.invert_yaxis()
ax.set_xlim(district_gap.min() - 20, district_gap.max() + 42)
ax.set_xlabel("AVERAGE MARKET GAP  /  ₹ PER QUINTAL", color=MUTED,
              fontsize=8.5, labelpad=7, fontweight="bold")
heading(ax, "04", "District market gap", "Top 8 · Dot ranking")
ax.tick_params(axis="y", colors=TEXT, labelsize=8.5, pad=4)
no
# 05 — Market price spread
ax = axes[4]
ax.set_facecolor(PANEL)
spread = df.groupby("Market_Name")["Price Spread"].mean().dropna().sort_values(ascending=False)
pie_colors = ["#D8B66C", "#35C9A5", "#E06D53", "#60728A", "#8C78B8", "#4C9DA8"][:len(spread)]
explode = [0.045 if name == spread.idxmax() else 0 for name in spread.index]
wedges, _, autotexts = ax.pie(
    spread.values,
    colors=pie_colors,
    startangle=90,
    counterclock=False,
    explode=explode,
    autopct=lambda pct: f"{pct:.1f}%",
    pctdistance=0.78,
    radius=0.98,
    wedgeprops={"width": 0.43, "edgecolor": BG, "linewidth": 2},
    textprops={"color": TEXT, "fontsize": 8.5, "fontweight": "bold"},
)
for label in autotexts:
    label.set_color(TEXT)
    label.set_fontweight("bold")
total_spread = spread.sum()
ax.text(0, 0.10, "TOTAL SPREAD", ha="center", va="center",
        color=MUTED, fontsize=8, fontweight="bold")
ax.text(0, -0.12, f"₹{total_spread:,.0f}", ha="center", va="center",
        color=TEXT, fontsize=11, fontweight="bold")
# Reserve a fixed left area for the donut and an in-panel column for its legend.
# This prevents the legend from spilling into the neighboring revenue chart.
ax.set_xlim(-1.10, 3.25)
ax.set_ylim(-1.20, 1.20)
ax.set_aspect("equal", adjustable="box")
ax.legend(
    wedges,
    [f"{name}  ₹{value:,.0f}" for name, value in spread.items()],
    loc="center left", bbox_to_anchor=(0.59, 0.5),
    frameon=False, labelcolor=TEXT, fontsize=7.5,
    title="PRICE SPREAD BY MARKET", title_fontsize=8,
    handlelength=0.9, labelspacing=1.15,
)
heading(ax, "05", "Market price spread", "Average · By market")

# 06 — Average monthly farmer revenue, split into year-by-year line charts
axes[5].remove()
month_order = list(range(1, 13))
month_labels = [calendar.month_abbr[m] for m in month_order]
year_analysis_df = (
    df.pivot_table(index="_month", columns="Year", values="Farmer Revenue",
                   aggfunc="mean")
    .reindex(month_order)
)
year_palette = [GOLD, JADE, SLATE, LILAC, CORAL]
all_values = year_analysis_df.to_numpy(dtype=float)
trend_min = float(pd.Series(all_values.ravel()).min()) - 35
trend_max = float(pd.Series(all_values.ravel()).max()) + 55
trend_grid = gs[1, 2].subgridspec(max(1, len(year_analysis_df.columns)), 1,
                                  hspace=0.08)

for idx, (year, series) in enumerate(year_analysis_df.items()):
    ax = fig.add_subplot(trend_grid[idx, 0])
    style(ax, grid_axis="y")
    color = year_palette[idx % len(year_palette)]
    values = series.to_numpy(dtype=float)

    # One consistent monthly line chart for each year, matching the supplied code.
    ax.plot(month_order, values, color=color, marker="o", markersize=3.2,
            linewidth=1.8, zorder=3)
    ax.fill_between(month_order, values, color=color, alpha=0.10)

    valid = series.dropna()
    if not valid.empty:
        peak_month = int(valid.idxmax())
        peak_value = float(valid.loc[peak_month])
        ax.scatter([peak_month], [peak_value], s=34, color=color,
                   edgecolor=TEXT, linewidth=0.8, zorder=4)
    ax.text(0.99, 0.82,
                f"PEAK  {calendar.month_abbr[peak_month]}  ·  ₹{peak_value:,.0f}",
                transform=ax.transAxes, ha="right", va="top",
                color=color, fontsize=7.5, fontweight="bold")

    ax.text(0.012, 0.80, str(int(year)), transform=ax.transAxes,
            ha="left", va="top", color=color, fontsize=8.5,
            fontweight="bold")
    ax.set_xlim(0.6, 12.4)
    ax.set_ylim(trend_min, trend_max)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"₹{v/1000:.1f}k"))
    ax.tick_params(axis="y", colors=MUTED, labelsize=7, pad=2)
    ax.set_xticks(month_order)
    if idx == len(year_analysis_df.columns) - 1:
        ax.set_xticklabels(month_labels, color=MUTED, fontsize=7, fontweight="bold")
        ax.tick_params(axis="x", length=0, pad=2)
    else:
        ax.set_xticklabels([])
        ax.tick_params(axis="x", length=0)
    if idx == 0:
        heading(ax, "06", "Revenue by year", "Monthly average · Peak highlighted")

# Footer details
fig.text(0.045, 0.035, "AGRIPRICE INTELLIGENCE", color=JADE,
         fontsize=8, fontweight="bold")
fig.text(0.955, 0.035, "FARMER PROFIT  •  MARKET SPREAD  •  REVENUE",
         color=MUTED, fontsize=8, fontweight="bold", ha="right")

fig.savefig(OUTPUT_FILE, dpi=240, bbox_inches="tight", facecolor=BG)
print(f"Dashboard saved to: {OUTPUT_FILE}")
plt.show()

