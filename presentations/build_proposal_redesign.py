"""Rebuild ThesisProposal.pdf as a 19-slide editable, professionally styled deck."""
from pathlib import Path
import sys
import zipfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle
import numpy as np
import pandas as pd
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "presentations"
DATA = ROOT / "data_clean"
WORK = HERE / "proposal_redesign_assets"
GENERATED = WORK / "generated"
OUTPUT = HERE / "ThesisProposal_Redesigned.pptx"
sys.path.insert(0, str(ROOT / "code"))
from plot_realignment_event_time import episode_matrix, load_data

FONT = "Arial"
NAVY = "142B45"
BURGUNDY = "8E3545"
TEAL = "278C89"
WARM_GRAY = "E8E5DF"
WHITE = "FFFFFF"
BLACK = "000000"
MUTED = "5C6670"
FAINT = "92989D"
LIGHT_BURGUNDY = "F3E8EB"
LIGHT_TEAL = "E5F1F0"
PALE_NAVY = "E8EDF2"
SLIDE_W = 13.333
SLIDE_H = 7.5

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 11,
    "text.color": f"#{NAVY}",
    "axes.labelcolor": f"#{BLACK}",
    "axes.edgecolor": f"#{BLACK}",
    "xtick.color": f"#{BLACK}",
    "ytick.color": f"#{BLACK}",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.facecolor": "white",
})


def rgb(value):
    return RGBColor.from_string(value)


def hex_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def mix_with_white(value, intensity):
    base = np.array(hex_rgb(value), dtype=float) / 255
    mixed = 1 - intensity + intensity * base
    return "#" + "".join(f"{round(channel * 255):02X}" for channel in mixed)


def add_rect(slide, x, y, w, h, fill, line=None, line_width=0.8):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(fill)
    if line:
        shape.line.color.rgb = rgb(line)
        shape.line.width = Pt(line_width)
    else:
        shape.line.fill.background()
    return shape


def add_text(slide, x, y, w, h, text, size=18, color=NAVY, bold=False,
             align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, italic=False,
             line_spacing=1.0, margin=0):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = Inches(margin)
    frame.margin_top = frame.margin_bottom = Inches(margin)
    frame.vertical_anchor = valign
    paragraph = frame.paragraphs[0]
    paragraph.text = text
    paragraph.alignment = align
    paragraph.line_spacing = line_spacing
    paragraph.space_before = Pt(0)
    paragraph.space_after = Pt(0)
    paragraph.font.name = FONT
    paragraph.font.size = Pt(size)
    paragraph.font.bold = bold
    paragraph.font.italic = italic
    paragraph.font.color.rgb = rgb(color)
    return box


def add_line(slide, x, y, w, color=WARM_GRAY, height=0.012):
    return add_rect(slide, x, y, w, height, color)


def new_slide(prs, background=WHITE):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb(background)
    return slide


def add_page_number(slide, number, dark=False):
    add_text(slide, 12.40, 7.10, 0.35, 0.18, str(number), 8.5,
             WARM_GRAY if dark else MUTED, True, align=PP_ALIGN.RIGHT)


def add_header(slide, number, kicker, title, subtitle=None):
    add_rect(slide, 0.62, 0.29, 0.055, 0.23, BURGUNDY)
    add_text(slide, 0.78, 0.27, 10.9, 0.25, kicker.upper(), 10.5, NAVY, True)
    add_rect(slide, 11.95, 0.29, 0.38, 0.035, BURGUNDY)
    add_rect(slide, 12.33, 0.29, 0.38, 0.035, TEAL)
    title_size = 27 if len(title) <= 57 else 24 if len(title) <= 78 else 22
    title_height = 0.74 if len(title) > 78 else 0.58
    add_text(slide, 0.62, 0.66, 12.05, title_height, title, title_size,
             NAVY, True, line_spacing=0.96)
    if subtitle:
        add_text(slide, 0.62, 1.40, 12.05, 0.30, subtitle, 12.5, MUTED)
        add_line(slide, 0.62, 1.79, 12.09)
    else:
        add_line(slide, 0.62, 1.48 if title_height > 0.58 else 1.37, 12.09)


def add_footer(slide, number, source):
    add_line(slide, 0.62, 6.97, 12.09)
    add_text(slide, 0.62, 7.08, 11.50, 0.22, source, 8.5, MUTED)
    add_page_number(slide, number)


def add_banner(slide, y, text, height=0.64, size=17):
    add_rect(slide, 0.62, y, 12.09, height, NAVY)
    add_rect(slide, 0.62, y, 0.07, height, TEAL)
    add_text(slide, 0.88, y + 0.07, 11.55, height - 0.14, text, size,
             WHITE, True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
             line_spacing=0.98)


def add_chevron(slide, x, y, w=0.28, h=0.40, color=MUTED):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.CHEVRON, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(color)
    shape.line.fill.background()
    return shape


def style_axis(ax, grid_axis="y"):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_visible(True)
    ax.spines[["left", "bottom"]].set_color("#000000")
    ax.spines[["left", "bottom"]].set_linewidth(1.0)
    ax.tick_params(axis="both", colors="#000000", length=3, width=0.8, pad=5)
    if grid_axis:
        ax.grid(axis=grid_axis, color=f"#{WARM_GRAY}", linewidth=0.75)
        ax.set_axisbelow(True)


def country_panel(iso3, start, end):
    columns = [
        "iso3", "year", "gdp_pc_growth", "turnover", "regime_change",
        "power_structure", "apparatus_restructuring", "severance", "entry",
    ]
    available = pd.read_csv(DATA / "panel_preliminary.csv", nrows=0).columns
    columns = [column for column in columns if column in available]
    panel = pd.read_csv(DATA / "panel_preliminary.csv", usecols=columns)
    selected = panel[
        panel["iso3"].eq(iso3) & panel["year"].between(start, end)
    ].sort_values("year")
    if selected.empty or selected["gdp_pc_growth"].isna().any():
        raise ValueError(f"Incomplete puzzle series for {iso3}")
    return selected


def prepare_logos():
    source = Image.open(WORK / "source_pages" / "slide_01.png").convert("RGB")
    crop = source.crop((110, 55, 490, 235))
    pixels = np.array(crop)
    background = pixels[0, 0].astype(float)
    distance = np.linalg.norm(pixels.astype(float) - background, axis=2)
    alpha = np.clip((distance - 3) * 22, 0, 255).astype(np.uint8)
    rgba = np.dstack([pixels, alpha])
    Image.fromarray(rgba, "RGBA").save(GENERATED / "university_marks.png")


def build_puzzle_figure():
    cuba = country_panel("CUB", 1984, 1995)
    colombia = country_panel("COL", 1997, 2008)
    colombia_2002 = colombia[colombia["year"].eq(2002)].iloc[0]
    assert colombia_2002["turnover"] == 1
    assert colombia_2002["power_structure"] == 0
    assert colombia_2002["apparatus_restructuring"] == 0
    assert colombia_2002["severance"] == 0
    assert colombia_2002["entry"] == 0

    fig, axes = plt.subplots(1, 2, figsize=(12.0, 4.40), sharey=True)
    fig.subplots_adjust(left=0.065, right=0.99, top=0.79, bottom=0.18, wspace=0.12)
    specifications = [
        (axes[0], cuba, "Cuba: Soviet severance", "1989–91\nSoviet withdrawal", BURGUNDY),
        (axes[1], colombia, "Colombia: government turnover", "2002\nTurnover", NAVY),
    ]
    for index, (ax, frame, title, event_label, accent) in enumerate(specifications):
        if index == 0:
            ax.axvspan(1989, 1991, color=f"#{accent}", alpha=0.10, linewidth=0)
            ax.axvline(1989, color=f"#{accent}", linewidth=1.8,
                       linestyle=(0, (4, 3)))
            ax.text(1990, 14.7, event_label, ha="center", va="top",
                    fontsize=12.5, color=f"#{accent}", fontweight="bold",
                    linespacing=1.15)
        else:
            ax.axvline(2002, color=f"#{accent}", linewidth=1.8,
                       linestyle=(0, (3, 2)))
            ax.text(2002.2, 14.7, event_label, ha="left", va="top",
                    fontsize=12.5, color=f"#{accent}", fontweight="bold",
                    linespacing=1.15)
        ax.axhline(0, color="#000000", linewidth=0.8, zorder=1)
        ax.plot(
            frame["year"], frame["gdp_pc_growth"], color=f"#{accent}",
            linewidth=2.4, linestyle="-" if index == 0 else (0, (5, 2)),
            marker="o" if index == 0 else "s", markersize=4.5,
            markeredgewidth=0, zorder=3,
        )
        ax.set_ylim(-21, 17)
        ax.set_yticks([-20, -10, 0, 10])
        ax.set_xlim(frame["year"].min() - 0.5, frame["year"].max() + 0.5)
        ax.set_xticks(np.arange(frame["year"].min() + 1, frame["year"].max() + 1, 4))
        ax.set_title(title, loc="left", fontsize=15.5, fontweight="bold",
                     pad=16, color=f"#{accent}")
        ax.tick_params(labelsize=10.5)
        style_axis(ax)
        ax.set_xlabel("Year", fontsize=11.5, labelpad=7, color="#000000")
    axes[0].set_ylabel("Annual growth (%)", fontsize=11.5, labelpad=8, color="#000000")
    fig.savefig(GENERATED / "motivation.png", dpi=240, facecolor="white")
    plt.close(fig)


def build_model_formula():
    fig = plt.figure(figsize=(12.0, 1.10), facecolor="none")
    fig.text(
        0.5, 0.72,
        r"$g_{it} = \alpha_i + \lambda_t + \beta_1\,\mathrm{Severance}_{it}"
        r" + \beta_2\,\mathrm{Entry}_{it} + \beta_3\,\mathrm{Turnover}_{it}$",
        ha="center", va="center", fontsize=25, color=f"#{NAVY}",
    )
    fig.text(
        0.5, 0.25,
        r"$\quad + \beta_4\,\mathrm{RegimeChange}_{it}"
        r" + \beta_5\,\mathrm{PowerStructure}_{it}"
        r" + \gamma'X_{it} + \varepsilon_{it}$",
        ha="center", va="center", fontsize=25, color=f"#{NAVY}",
    )
    fig.savefig(GENERATED / "empirical_model.png", dpi=240, transparent=True)
    plt.close(fig)


def weighted_mean(frame, value, weight):
    valid = frame[value].notna() & frame[weight].notna()
    return np.average(frame.loc[valid, value], weights=frame.loc[valid, weight])


def source_results():
    cells = pd.read_csv(DATA / "step6_cell_frequencies_preliminary.csv")
    cells = cells[
        cells["analysis_status"].eq("preliminary")
        & cells["date_rule"].eq("start")
        & cells["case_selection"].eq("current_coded_state")
    ]
    results = {}
    for category in ["severance", "entry_richer", "none"]:
        group = cells[cells["external_realignment"].eq(category)]
        results[category] = {
            "n": int(group["n_country_years"].sum()),
            "growth": weighted_mean(group, "mean_growth_5y", "n_growth_5y"),
        }
    assert results["severance"]["n"] == 20
    assert results["entry_richer"]["n"] == 20
    assert results["none"]["n"] == 4335
    assert np.isclose(results["severance"]["growth"], -3.28, atol=0.005)
    assert np.isclose(results["entry_richer"]["growth"], 3.43, atol=0.005)
    assert np.isclose(results["none"]["growth"], 2.23, atol=0.005)

    baseline = cells[
        cells["external_realignment"].eq("none") & cells["domestic_change"].eq("none")
    ].iloc[0]
    country_cells = pd.read_csv(DATA / "step6_country_year_cells_preliminary.csv")
    panel = pd.read_csv(
        DATA / "panel_preliminary.csv", usecols=["iso3", "year", "turnover", "regime_change"]
    )
    merged = country_cells.merge(panel, on=["iso3", "year"], how="left", validate="one_to_one")
    turnover = merged[
        merged["analysis_status"].eq("preliminary")
        & merged["domestic_change"].eq("turnover_or_formal_only")
        & merged["external_realignment"].eq("none")
        & merged["turnover"].eq(1)
        & merged["regime_change"].eq(0)
    ]
    growth = turnover["growth_forward_5y"].dropna()
    disruption = turnover["disruption_forward_5y"].dropna()
    acceleration = turnover["acceleration_onset_forward_8y"].dropna()
    results["h1"] = {
        "baseline_growth": float(baseline["mean_growth_5y"]),
        "baseline_growth_n": int(baseline["n_growth_5y"]),
        "baseline_disruption": float(baseline["rate_disruption_5y"] * 100),
        "baseline_disruption_n": int(baseline["n_disruption_5y"]),
        "baseline_acceleration": float(baseline["rate_acceleration_onset_8y"] * 100),
        "baseline_acceleration_n": int(baseline["n_acceleration_onset_8y"]),
        "turnover_growth": float(growth.mean()),
        "turnover_growth_n": len(growth),
        "turnover_disruption": float(disruption.mean() * 100),
        "turnover_disruption_n": len(disruption),
        "turnover_acceleration": float(acceleration.mean() * 100),
        "turnover_acceleration_n": len(acceleration),
    }
    assert results["h1"]["baseline_growth_n"] == 2119
    assert results["h1"]["baseline_disruption_n"] == 2262
    assert results["h1"]["baseline_acceleration_n"] == 2093
    assert results["h1"]["turnover_growth_n"] == 417
    assert results["h1"]["turnover_disruption_n"] == 417
    assert results["h1"]["turnover_acceleration_n"] == 390
    return results


def build_event_time():
    panel, events, _ = load_data()
    fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.25))
    fig.subplots_adjust(left=0.065, right=0.99, top=0.75, bottom=0.17, wspace=0.13)
    specifications = [
        ("severance", "Severance", BURGUNDY),
        ("entry_richer", "Richer entry", TEAL),
    ]
    for index, (event_type, label, accent) in enumerate(specifications):
        ax = axes[index]
        typed = events[events["event_type"].eq(event_type)]
        matrix = episode_matrix(typed, panel, 5)
        for _, trajectory in matrix.iterrows():
            ax.plot(matrix.columns, trajectory.to_numpy(), color="#8B8B85",
                    alpha=0.34, linewidth=0.70, zorder=2)
        ax.plot(matrix.columns, matrix.mean(axis=0).to_numpy(), color=f"#{accent}",
                linewidth=2.6, zorder=4)
        ax.set_xlim(-5.15, 5.15)
        ax.set_ylim(-15, 15)
        ax.set_xticks([-5, -3, 0, 3, 5])
        ax.set_yticks([-15, -10, -5, 0, 5, 10, 15])
        ax.axhline(0, color="#000000", linewidth=0.8, zorder=1)
        ax.axvline(0, color="#000000", linewidth=0.9,
                   linestyle=(0, (2, 3)), zorder=1)
        style_axis(ax)
        ax.tick_params(labelsize=10)
        if index == 1:
            ax.tick_params(axis="y", labelleft=False)
        else:
            ax.set_ylabel("Annual real GDP-per-capita growth (%)", fontsize=11)
        ax.set_xlabel("Years from realignment start", fontsize=11, labelpad=7)
        ax.set_title(label, loc="left", fontsize=15.5, fontweight="bold",
                     color=f"#{accent}", pad=27)
        counts = matrix.notna().sum(axis=0)
        ax.text(0, 1.035,
                f"{len(matrix)} episodes · {counts.min()}–{counts.max()} observed per event year",
                transform=ax.transAxes, ha="left", va="bottom", fontsize=9.5,
                color=f"#{MUTED}")
    fig.legend(
        handles=[
            Line2D([0], [0], color="#8B8B85", alpha=0.55, linewidth=1.0,
                   label="Country-event trajectory"),
            Line2D([0], [0], color=f"#{NAVY}", linewidth=2.4,
                   label="Average across observed episodes"),
        ],
        loc="upper left", bbox_to_anchor=(0.065, 0.99), frameon=False,
        ncol=2, fontsize=9.5, handlelength=2.5, columnspacing=2.0,
    )
    fig.savefig(GENERATED / "event_time.png", dpi=240, facecolor="white")
    plt.close(fig)


def build_growth_chart(results):
    labels = [
        f"Severance\n{results['severance']['n']} valid N",
        f"Richer entry\n{results['entry_richer']['n']} valid N",
        f"No realignment / no turnover\n{results['h1']['baseline_growth_n']:,} valid N",
    ]
    values = [
        results["severance"]["growth"],
        results["entry_richer"]["growth"],
        results["h1"]["baseline_growth"],
    ]
    colors = [f"#{BURGUNDY}", f"#{TEAL}", f"#{WARM_GRAY}"]
    fig, ax = plt.subplots(figsize=(11.7, 3.50))
    fig.subplots_adjust(left=0.075, right=0.99, top=0.94, bottom=0.25)
    bars = ax.bar(np.arange(3), values, width=0.56, color=colors,
                  edgecolor=[f"#{BURGUNDY}", f"#{TEAL}", f"#{NAVY}"], linewidth=0.8)
    ax.axhline(0, color="#000000", linewidth=1.0)
    ax.set_ylim(-5, 5)
    ax.set_yticks([-4, -2, 0, 2, 4])
    ax.set_ylabel("Mean annual growth (%)", fontsize=12, labelpad=8)
    ax.set_xticks(np.arange(3), labels, fontsize=12)
    ax.tick_params(axis="y", labelsize=10.5)
    ax.tick_params(axis="x", length=0, pad=8)
    style_axis(ax)
    for bar, value, color in zip(bars, values, [BURGUNDY, TEAL, NAVY]):
        ax.text(bar.get_x() + bar.get_width() / 2,
                value + (0.25 if value >= 0 else -0.25), f"{value:+.2f}%",
                ha="center", va="bottom" if value >= 0 else "top",
                fontsize=16, fontweight="bold", color=f"#{color}")
    fig.savefig(GENERATED / "results_growth.png", dpi=240, facecolor="white")
    plt.close(fig)


def build_four_group_growth_chart(results):
    h1 = results["h1"]
    labels = [
        f"No realignment /\nno turnover\n{h1['baseline_growth_n']:,} valid N",
        f"Turnover only /\nno realignment\n{h1['turnover_growth_n']:,} valid N",
        f"Severance\n{results['severance']['n']} valid N",
        f"Richer entry\n{results['entry_richer']['n']} valid N",
    ]
    values = [
        h1["baseline_growth"], h1["turnover_growth"],
        results["severance"]["growth"], results["entry_richer"]["growth"],
    ]
    accents = [NAVY, NAVY, BURGUNDY, TEAL]
    bars_colors = [WARM_GRAY, NAVY, BURGUNDY, TEAL]
    fig, ax = plt.subplots(figsize=(11.7, 3.25))
    fig.subplots_adjust(left=0.075, right=0.99, top=0.94, bottom=0.29)
    bars = ax.bar(np.arange(4), values, width=0.56,
                  color=[f"#{color}" for color in bars_colors],
                  edgecolor=[f"#{color}" for color in accents], linewidth=0.8)
    ax.axhline(0, color="#000000", linewidth=1.0)
    ax.set_ylim(-5, 5)
    ax.set_yticks([-4, -2, 0, 2, 4])
    ax.set_ylabel("Five-year forward growth (%)", fontsize=12, labelpad=8)
    ax.set_xticks(np.arange(4), labels, fontsize=11.5)
    ax.tick_params(axis="y", labelsize=10.5)
    ax.tick_params(axis="x", length=0, pad=8)
    style_axis(ax)
    for bar, value, color in zip(bars, values, accents):
        ax.text(bar.get_x() + bar.get_width() / 2,
                value + (0.25 if value >= 0 else -0.25), f"{value:+.2f}%",
                ha="center", va="bottom" if value >= 0 else "top",
                fontsize=15.5, fontweight="bold", color=f"#{color}")
    fig.savefig(GENERATED / "results_four_group_growth.png", dpi=240, facecolor="white")
    plt.close(fig)


def build_growth_disruption_chart(results):
    h1 = results["h1"]
    fig, axes = plt.subplots(1, 2, figsize=(11.7, 3.25))
    fig.subplots_adjust(left=0.065, right=0.99, top=0.82, bottom=0.30, wspace=0.26)
    panels = [
        (axes[0], "Five-year forward growth (%)",
         [h1["baseline_growth"], h1["turnover_growth"]],
         [h1["baseline_growth_n"], h1["turnover_growth_n"]], 3.2, [0, 1, 2, 3], 2),
        (axes[1], "Disruption within five years (%)",
         [h1["baseline_disruption"], h1["turnover_disruption"]],
         [h1["baseline_disruption_n"], h1["turnover_disruption_n"]], 30, [0, 10, 20, 30], 1),
    ]
    for ax, title, values, samples, upper, ticks, decimals in panels:
        labels = [f"No domestic\nevent\n{samples[0]:,} valid N",
                  f"Turnover\nonly\n{samples[1]:,} valid N"]
        bars = ax.bar(np.arange(2), values, width=0.50,
                      color=[f"#{WARM_GRAY}", f"#{BURGUNDY}"],
                      edgecolor=[f"#{NAVY}", f"#{BURGUNDY}"], linewidth=0.8)
        ax.set_title(title, fontsize=13.5, fontweight="bold", pad=12, color=f"#{NAVY}")
        ax.set_ylim(0, upper)
        ax.set_yticks(ticks)
        ax.set_xticks(np.arange(2), labels, fontsize=11.5)
        ax.tick_params(axis="y", labelsize=10.5)
        ax.tick_params(axis="x", length=0, pad=8)
        style_axis(ax)
        for bar, value, color in zip(bars, values, [NAVY, BURGUNDY]):
            ax.text(bar.get_x() + bar.get_width() / 2, value + upper * 0.025,
                    f"{value:.{decimals}f}%", ha="center", va="bottom",
                    fontsize=15, fontweight="bold", color=f"#{color}")
    fig.savefig(GENERATED / "results_growth_disruption.png", dpi=240, facecolor="white")
    plt.close(fig)


def histogram_edges(series_list, width=2.5):
    values = pd.concat(series_list, ignore_index=True)
    lower = np.floor(values.min() / width) * width
    upper = np.ceil(values.max() / width) * width + width
    return lower, upper, np.arange(lower, upper + width / 2, width)


def build_episode_histogram():
    episodes = pd.read_csv(DATA / "step6_realignment_outcomes_preliminary.csv")
    episodes = episodes[
        episodes["analysis_status"].eq("preliminary")
        & episodes["date_rule"].eq("start")
        & episodes["eligible_1960_2019"]
        & episodes["type"].isin(["severance", "entry"])
    ].copy()
    values = episodes["growth_forward_5y"].dropna()
    cells = pd.read_csv(DATA / "step6_country_year_cells_preliminary.csv")
    comparison_pool = cells[
        cells["analysis_status"].eq("preliminary")
        & cells["domestic_change"].eq("none")
        & cells["external_realignment"].eq("none")
        & cells["growth_forward_5y"].notna()
    ]
    comparison = comparison_pool.sample(n=46, replace=False, random_state=20261119)
    comparison_values = comparison["growth_forward_5y"]
    assert len(episodes) == 46 and len(values) == 46
    assert episodes["type"].value_counts().to_dict() == {"severance": 23, "entry": 23}
    assert len(comparison_pool) == 2119 and len(comparison) == 46
    lower, upper, edges = histogram_edges([values, comparison_values])
    comparison_counts, _ = np.histogram(comparison_values, bins=edges)
    severance_counts, _ = np.histogram(
        episodes.loc[episodes["type"].eq("severance"), "growth_forward_5y"], bins=edges)
    entry_counts, _ = np.histogram(
        episodes.loc[episodes["type"].eq("entry"), "growth_forward_5y"], bins=edges)
    assert comparison_counts.sum() == 46 and severance_counts.sum() == 23 and entry_counts.sum() == 23

    fig, ax = plt.subplots(figsize=(11.8, 4.55))
    fig.subplots_adjust(left=0.075, right=0.99, top=0.91, bottom=0.16)
    ax.bar(edges[:-1], comparison_counts, width=2.5, align="edge",
           color=f"#{WARM_GRAY}", edgecolor="white", linewidth=0.7, zorder=2)
    ax.bar(edges[:-1], severance_counts, width=2.5, align="edge",
           color=f"#{BURGUNDY}", edgecolor=f"#{BURGUNDY}", linewidth=0.7, alpha=0.60, zorder=3)
    ax.bar(edges[:-1], entry_counts, width=2.5, align="edge",
           color=f"#{TEAL}", edgecolor=f"#{TEAL}", linewidth=0.7, alpha=0.60, zorder=3)
    ax.axvline(0, color="#000000", linewidth=1.0, zorder=4)
    ax.set_xlim(edges[0], edges[-1])
    ax.set_xticks(np.arange(np.ceil(lower / 5) * 5, upper, 5))
    ax.set_ylim(0, max(comparison_counts.max(), severance_counts.max(), entry_counts.max()) + 1.4)
    ax.set_yticks(np.arange(0, int(ax.get_ylim()[1]) + 1, 2))
    ax.set_xlabel("Mean annual real GDP-per-capita growth, years t+1 to t+5 (%)", fontsize=11.5, labelpad=8)
    ax.set_ylabel("Observations", fontsize=11.5, labelpad=8)
    style_axis(ax)
    handles = [
        Patch(facecolor=f"#{WARM_GRAY}", edgecolor=f"#{NAVY}", linewidth=0.5,
              label="No realignment / no turnover (46)"),
        Patch(facecolor=f"#{BURGUNDY}", edgecolor=f"#{BURGUNDY}", alpha=0.60, label="Severance (23)"),
        Patch(facecolor=f"#{TEAL}", edgecolor=f"#{TEAL}", alpha=0.60, label="Entry (23)"),
    ]
    ax.legend(handles=handles, loc="upper right", frameon=False, fontsize=10.5)
    fig.savefig(GENERATED / "episode_histogram.png", dpi=240, facecolor="white")
    plt.close(fig)


def build_turnover_histogram():
    cells = pd.read_csv(DATA / "step6_country_year_cells_preliminary.csv")
    panel = pd.read_csv(DATA / "panel_preliminary.csv", usecols=["iso3", "year", "turnover", "regime_change"])
    data = cells.merge(panel, on=["iso3", "year"], how="left", validate="one_to_one")
    baseline = data[
        data["analysis_status"].eq("preliminary")
        & data["domestic_change"].eq("none")
        & data["external_realignment"].eq("none")
        & data["growth_forward_5y"].notna()
    ]["growth_forward_5y"]
    turnover = data[
        data["analysis_status"].eq("preliminary")
        & data["domestic_change"].eq("turnover_or_formal_only")
        & data["external_realignment"].eq("none")
        & data["turnover"].eq(1)
        & data["regime_change"].eq(0)
        & data["growth_forward_5y"].notna()
    ]["growth_forward_5y"]
    assert len(baseline) == 2119 and len(turnover) == 417
    lower, upper, edges = histogram_edges([baseline, turnover])
    baseline_counts, _ = np.histogram(baseline, bins=edges)
    turnover_counts, _ = np.histogram(turnover, bins=edges)
    baseline_shares = 100 * baseline_counts / len(baseline)
    turnover_shares = 100 * turnover_counts / len(turnover)

    fig, ax = plt.subplots(figsize=(11.8, 4.55))
    fig.subplots_adjust(left=0.075, right=0.99, top=0.91, bottom=0.16)
    ax.bar(edges[:-1], baseline_shares, width=2.5, align="edge",
           color=f"#{WARM_GRAY}", edgecolor="white", linewidth=0.7, zorder=2)
    ax.bar(edges[:-1], turnover_shares, width=2.5, align="edge",
           color=f"#{BURGUNDY}", edgecolor=f"#{BURGUNDY}", linewidth=0.7, alpha=0.60, zorder=3)
    ax.axvline(0, color="#000000", linewidth=1.0, zorder=4)
    upper_y = np.ceil(max(baseline_shares.max(), turnover_shares.max()) * 1.15 / 5) * 5
    ax.set_xlim(edges[0], edges[-1])
    ax.set_xticks(np.arange(np.ceil(lower / 5) * 5, upper, 5))
    ax.set_ylim(0, upper_y)
    ax.set_yticks(np.arange(0, upper_y + 1, 5))
    ax.set_xlabel("Mean annual real GDP-per-capita growth, years t+1 to t+5 (%)", fontsize=11.5, labelpad=8)
    ax.set_ylabel("Share within group (%)", fontsize=11.5, labelpad=8)
    style_axis(ax)
    handles = [
        Patch(facecolor=f"#{WARM_GRAY}", edgecolor=f"#{NAVY}", linewidth=0.5,
              label=f"No realignment / no turnover ({len(baseline):,})"),
        Patch(facecolor=f"#{BURGUNDY}", edgecolor=f"#{BURGUNDY}", alpha=0.60,
              label=f"Turnover only / no realignment ({len(turnover):,})"),
    ]
    ax.legend(handles=handles, loc="upper right", frameon=False, fontsize=10.5)
    fig.savefig(GENERATED / "turnover_histogram.png", dpi=240, facecolor="white")
    plt.close(fig)


def country_table_data():
    countries = pd.read_csv(DATA / "countries.csv")
    episodes = pd.read_csv(DATA / "episodes.csv")
    disruptions = pd.read_csv(DATA / "disruption_episodes.csv")
    accelerations = pd.read_csv(DATA / "acceleration_episodes.csv")
    episodes = episodes[episodes["iso3"].isin(countries["iso3"])]
    frame = countries.merge(
        episodes["iso3"].value_counts().rename("Realignments"),
        left_on="iso3", right_index=True, how="left",
    ).merge(
        disruptions["iso3"].value_counts().rename("Disruptions"),
        left_on="iso3", right_index=True, how="left",
    ).merge(
        accelerations["iso3"].value_counts().rename("Accelerations"),
        left_on="iso3", right_index=True, how="left",
    )
    count_columns = ["Realignments", "Disruptions", "Accelerations"]
    frame[count_columns] = frame[count_columns].fillna(0).astype(int)
    order = ["Latin America", "Europe", "Post-Soviet", "East Asia"]
    frame["region"] = pd.Categorical(frame["region"], categories=order, ordered=True)
    frame = frame.sort_values(["region", "country"], kind="stable").reset_index(drop=True)
    assert len(frame) == 73
    return frame, order


def draw_country_table_panel(ax, frame, maxima):
    count_columns = ["Realignments", "Disruptions", "Accelerations"]
    region_colors = {
        "Latin America": TEAL,
        "Europe": NAVY,
        "Post-Soviet": BURGUNDY,
        "East Asia": WARM_GRAY,
    }
    count_colors = {"Realignments": NAVY, "Disruptions": BURGUNDY, "Accelerations": TEAL}
    widths = np.array([0.065, 0.245, 0.165, 0.145, 0.13, 0.12, 0.13])
    widths = widths / widths.sum()
    starts = np.r_[0, np.cumsum(widths)[:-1]]
    n = len(frame)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, n + 1)
    ax.axis("off")
    headers = ["ISO3", "Country", "Region", "Coding window"] + count_columns

    for row in range(n + 1):
        y = n - row
        for col, (x, width) in enumerate(zip(starts, widths)):
            fill = WHITE
            text_color = NAVY
            bold = False
            font_size = 6.3
            align = "center"
            if row == 0:
                fill = NAVY
                text_color = WHITE
                bold = True
                font_size = 5.9
                value = headers[col]
            else:
                record = frame.iloc[row - 1]
                values = [record["iso3"], record["country"], str(record["region"]),
                          f"{record['coding_start']}–{record['coding_end']}"] + [str(record[c]) for c in count_columns]
                value = values[col]
                if col == 1:
                    align = "left"
                if col == 2:
                    fill = region_colors[str(record["region"])]
                    text_color = NAVY if str(record["region"]) == "East Asia" else WHITE
                    font_size = 5.8
                elif col >= 4:
                    column = headers[col]
                    count = int(record[column])
                    if count:
                        intensity = 0.12 + 0.76 * count / maxima[column]
                        fill = mix_with_white(count_colors[column], intensity).lstrip("#")
                        text_color = WHITE if intensity > 0.55 else NAVY
                        bold = True
            ax.add_patch(Rectangle((x, y), width, 1, facecolor=f"#{fill}",
                                   edgecolor="#C9C7C2", linewidth=0.30))
            text_x = x + (0.012 if align == "left" else width / 2)
            ax.text(text_x, y + 0.5, value, ha=align, va="center",
                    fontsize=font_size, color=f"#{text_color}",
                    fontweight="bold" if bold else "normal", clip_on=True)


def build_country_table():
    frame, order = country_table_data()
    maxima = {column: max(int(frame[column].max()), 1)
              for column in ["Realignments", "Disruptions", "Accelerations"]}
    fig = plt.figure(figsize=(12.2, 4.75), facecolor="white")
    left = fig.add_axes([0.005, 0.005, 0.49, 0.99])
    right = fig.add_axes([0.505, 0.005, 0.49, 0.99])
    draw_country_table_panel(left, frame.iloc[:37], maxima)
    draw_country_table_panel(right, frame.iloc[37:], maxima)
    fig.savefig(GENERATED / "country_table.png", dpi=300, facecolor="white")
    plt.close(fig)
    return frame, order


def prepare_graphics():
    GENERATED.mkdir(parents=True, exist_ok=True)
    prepare_logos()
    build_puzzle_figure()
    build_model_formula()
    results = source_results()
    build_event_time()
    build_growth_chart(results)
    build_four_group_growth_chart(results)
    build_growth_disruption_chart(results)
    build_episode_histogram()
    build_turnover_histogram()
    table, region_order = build_country_table()
    return results, table, region_order


def build_deck(results, table, region_order):
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)
    prs.core_properties.title = "Economic Development, a Political Materialism perspective"
    prs.core_properties.subject = "Thesis proposal presentation — redesigned"
    prs.core_properties.author = "Carlos Gustavo Salas Flores"
    prs.core_properties.keywords = "political materialism, economic development, realignment"

    slide = new_slide(prs, NAVY)
    add_rect(slide, 0, 0, 0.12, 4.85, BURGUNDY)
    add_rect(slide, 0, 4.85, 0.12, 2.65, TEAL)
    slide.shapes.add_picture(str(GENERATED / "university_marks.png"), Inches(0.82), Inches(0.45),
                             width=Inches(2.60), height=Inches(1.23))
    add_rect(slide, 0.86, 2.04, 0.58, 0.055, BURGUNDY)
    add_rect(slide, 1.44, 2.04, 0.58, 0.055, TEAL)
    add_text(slide, 0.84, 2.30, 11.70, 1.48,
             "Economic Development,\na Political Materialism perspective",
             35, WHITE, True, line_spacing=0.95)
    add_line(slide, 0.86, 4.04, 3.00, WARM_GRAY, 0.018)
    add_text(slide, 0.86, 4.34, 10.8, 0.40, "Carlos Gustavo Salas Flores", 22, WHITE, True)
    add_text(slide, 0.86, 4.95, 10.8, 0.36, "Beijing Normal University", 19, WARM_GRAY)
    add_text(slide, 0.86, 5.49, 10.8, 0.36, "Oct 2026", 19, WARM_GRAY)
    add_text(slide, 0.86, 6.93, 11.75, 0.26,
             "Link to Github project: https://github.com/yuseicarlos2560/Economic-Development-through-Political-Materialism/tree/main",
             8.8, WARM_GRAY)
    add_page_number(slide, 1, dark=True)

    slide = new_slide(prs)
    add_header(slide, 2, "Motivation",
               "Cuba’s economy collapsed after losing Soviet support; Colombia’s continued after a presidential election")
    slide.shapes.add_picture(str(GENERATED / "motivation.png"), Inches(0.62), Inches(1.60),
                             width=Inches(12.09), height=Inches(4.44))
    add_footer(slide, 2, "Source: The World Bank")

    slide = new_slide(prs)
    add_header(slide, 3, "Research question",
               "The study separates domestic political change and international relations")
    add_rect(slide, 0.84, 1.92, 11.62, 2.68, WARM_GRAY)
    add_rect(slide, 0.84, 1.92, 0.10, 2.68, BURGUNDY)
    add_text(slide, 1.22, 2.10, 10.80, 2.30,
             "Which changes in a country's political and international situation produce major economic discontinuities?",
             29, NAVY, False, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.05)
    add_text(slide, 1.00, 5.13, 11.25, 0.94,
             "The project separates rulers, political reforms, and relations to great powers using observable events.",
             18.5, MUTED, line_spacing=1.06)
    add_page_number(slide, 3)

    slide = new_slide(prs)
    add_header(slide, 4, "Findings preview",
               "Early results show lower growth after severance and higher growth after richer entry")
    add_text(slide, 0.68, 1.64, 11.95, 0.38,
             "Mean annual real GDP-per-capita growth, years 1–5 after interval start",
             17, MUTED)
    cards = [
        (2.24, LIGHT_BURGUNDY, BURGUNDY, "1", "Severance", "-3.28%", "20 country-years"),
        (3.43, LIGHT_TEAL, TEAL, "2", "Richer entry", "+3.43%", "20 country-years"),
        (4.62, WARM_GRAY, NAVY, "3", "No realignment", "+2.23%", "4,335 country-years"),
    ]
    for y, fill, accent, number, label, value, sample in cards:
        add_rect(slide, 0.68, y, 11.95, 0.96, fill)
        add_rect(slide, 0.68, y, 0.07, 0.96, accent)
        add_text(slide, 0.96, y + 0.24, 0.38, 0.36, number, 19, accent, True)
        add_text(slide, 1.55, y + 0.23, 3.20, 0.40, label, 21, NAVY, True)
        add_text(slide, 5.10, y + 0.10, 2.55, 0.62, value, 31, accent, True, align=PP_ALIGN.RIGHT)
        add_text(slide, 8.18, y + 0.28, 3.93, 0.36, sample, 16, MUTED, align=PP_ALIGN.RIGHT)
    add_text(slide, 0.68, 6.08, 11.95, 0.34, "Preliminary descriptive statistics",
             14, NAVY, True, align=PP_ALIGN.CENTER)
    add_page_number(slide, 4)

    slide = new_slide(prs)
    add_header(slide, 5, "Roadmap", "Agenda")
    sections = ["Literature", "Framework & Hypotheses", "Data & Measurement",
                "Empirical Design", "Results", "Robustness & Limitations", "Conclusion"]
    for index, section in enumerate(sections, start=1):
        y = 1.62 + (index - 1) * 0.69
        add_text(slide, 0.86, y + 0.10, 0.55, 0.32, f"{index:02d}", 16,
                 BURGUNDY if index % 2 else TEAL, True)
        add_text(slide, 1.65, y + 0.04, 10.40, 0.43, section, 21, NAVY, bold=index == 1)
        if index < len(sections):
            add_line(slide, 1.65, y + 0.56, 10.45)
    add_page_number(slide, 5)

    slide = new_slide(prs)
    add_header(slide, 6, "Literature", "Three issues motivate the research design")
    literature = [
        (1.60, "01", "Political measurement",
         "Polity scores contain measurement error that can distort inference. Recent backsliding trends also differ between expert-coded and objective indicators.",
         "Treier & Jackman 2008; Little & Meng 2024"),
        (3.12, "02", "Institutional classifications",
         "Inclusive/extractive categories rely partly on property rights and expropriation outcomes. An unspecified time horizon also makes delayed failure difficult to falsify.",
         "Acemoglu et al. 2001, 2005; Acemoglu & Robinson 2012"),
        (4.64, "03", "Democracy and growth",
         "Existing estimates do not separately identify government turnover, power-structure transformation, and external realignment as distinct events.",
         "Acemoglu et al. 2019"),
    ]
    for y, number, heading, statement, citation in literature:
        add_rect(slide, 0.68, y, 11.95, 1.40, WARM_GRAY)
        add_rect(slide, 0.68, y, 0.06, 1.40, BURGUNDY)
        add_text(slide, 0.92, y + 0.17, 0.42, 0.34, number, 17, BURGUNDY, True)
        add_text(slide, 1.52, y + 0.16, 2.82, 0.82, heading, 18.5, NAVY, True)
        add_text(slide, 4.53, y + 0.12, 7.69, 0.82, statement, 15.5, NAVY, line_spacing=1.0)
        add_text(slide, 4.53, y + 1.06, 7.69, 0.24, citation, 12.5, MUTED)
    add_banner(slide, 6.23,
               "This project compares observable domestic and international events with separately coded outcomes.",
               height=0.63, size=15.5)
    add_page_number(slide, 6)

    slide = new_slide(prs)
    add_header(slide, 7, "Theoretical framework",
               "The framework separates domestic political change from international position")
    add_text(slide, 0.68, 1.70, 1.30, 0.30, "AJR 2012", 14, MUTED, True)
    ajr = [(2.10, 2.45, "Political\nInstitutions"), (5.27, 2.45, "Economic\nInstitutions"),
           (8.44, 2.45, "Economic\noutcomes")]
    for index, (x, w, label) in enumerate(ajr):
        add_rect(slide, x, 1.58, w, 0.72, WARM_GRAY)
        add_text(slide, x + 0.10, 1.62, w - 0.20, 0.62, label, 16, NAVY, True,
                 align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=0.95)
        if index < 2:
            add_chevron(slide, x + w + 0.22, 1.73, color=NAVY)
    add_text(slide, 0.68, 2.70, 1.30, 0.30, "This project", 14, TEAL, True)
    framework = [
        (0.68, "Who rules", WARM_GRAY, NAVY),
        (3.12, "How power\nis organized", WARM_GRAY, NAVY),
        (5.56, "Through what\napparatus", WARM_GRAY, NAVY),
        (8.00, "International\nposition", LIGHT_TEAL, TEAL),
        (10.44, "Economic\noutcomes", PALE_NAVY, NAVY),
    ]
    for index, (x, label, fill, accent) in enumerate(framework):
        add_rect(slide, x, 2.62, 1.96, 1.32, fill)
        add_rect(slide, x, 2.62, 1.96, 0.055, accent)
        add_text(slide, x + 0.11, 2.76, 1.74, 1.00, label, 17, accent, True,
                 align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=0.96)
        if index < len(framework) - 1:
            add_chevron(slide, x + 2.06, 3.08, color=NAVY)
    add_rect(slide, 0.68, 4.38, 11.72, 0.91, WARM_GRAY)
    add_text(slide, 0.94, 4.50, 11.20, 0.65,
             "External realignment changes international position; material capabilities link that change to economic outcomes.",
             17.5, NAVY, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(slide, 0.82, 5.66, 11.44, 0.40,
             "Market access · capital · technology · energy · security guarantees",
             15.5, MUTED, align=PP_ALIGN.CENTER)
    add_page_number(slide, 7)

    slide = new_slide(prs)
    add_header(slide, 8, "Hypotheses", "Three hypotheses connect domestic and international change")
    hypotheses = [
        (1.68, 1.24, "H1", "Turnover or nominal regime change alone produces no major economic discontinuity.",
         "Domestic events", BURGUNDY, LIGHT_BURGUNDY),
        (3.13, 1.24, "H2", "Severance produces disruption; entry into a richer sphere produces acceleration.",
         "International position\n→ outcomes", TEAL, LIGHT_TEAL),
        (4.58, 1.48, "H3", "Domestic change produces discontinuity only with realignment; realignment produces the predicted outcome with or without domestic change.",
         "Domestic ×\ninternational", NAVY, WARM_GRAY),
    ]
    for y, height, label, statement, link, accent, fill in hypotheses:
        add_rect(slide, 0.68, y, 11.95, height, fill)
        add_rect(slide, 0.68, y, 0.07, height, accent)
        add_text(slide, 0.96, y + 0.20, 0.70, 0.42, label, 23, accent, True)
        add_text(slide, 1.85, y + 0.12, 7.98, height - 0.24, statement, 18.5, NAVY,
                 valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(slide, 10.10, y + 0.14, 2.16, height - 0.28, link, 15.5, MUTED,
                 align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_page_number(slide, 8)

    slide = new_slide(prs)
    add_header(slide, 9, "Data and measurement", "The dataset links observable events to economic outcomes")
    metrics = [(0.68, "73", "countries", 27), (3.70, "1945–2019", "event-coding window", 23),
               (6.72, "73", "realignment episodes", 27), (9.74, "64 / 7 / 2", "source grades A/B/C", 23)]
    for index, (x, value, label, size) in enumerate(metrics):
        add_rect(slide, x, 1.68, 2.89, 1.28, WARM_GRAY)
        add_rect(slide, x, 1.68, 2.89, 0.055, BURGUNDY if index < 2 else TEAL)
        add_text(slide, x + 0.15, 1.88, 2.59, 0.46, value, size, NAVY, True, align=PP_ALIGN.CENTER)
        add_text(slide, x + 0.15, 2.42, 2.59, 0.34, label, 15, MUTED, align=PP_ALIGN.CENTER)
    add_rect(slide, 0.68, 3.25, 5.77, 0.87, WARM_GRAY)
    add_text(slide, 0.90, 3.47, 5.33, 0.40, "46 entries · 25 severances", 19, NAVY, True,
             align=PP_ALIGN.CENTER)
    add_rect(slide, 6.70, 3.25, 5.93, 0.87, LIGHT_TEAL)
    add_text(slide, 6.92, 3.34, 5.49, 0.65, "Realignment: ≥2 of 4 indicator families within 3 years",
             17, TEAL, True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_rect(slide, 0.68, 4.43, 11.95, 0.78, WARM_GRAY)
    add_text(slide, 0.94, 4.61, 11.43, 0.40,
             "Security · economic dependence · bloc membership · coercion", 18, NAVY,
             align=PP_ALIGN.CENTER)
    add_banner(slide, 5.60, "Every episode has a source trail · coding rules and sources in B2–B3",
               height=0.70, size=16)
    add_page_number(slide, 9)

    slide = new_slide(prs)
    add_rect(slide, 0.62, 0.30, 0.055, 0.54, BURGUNDY)
    add_text(slide, 0.80, 0.28, 11.75, 0.46, "The 73-country panel, 1945–2019", 25, NAVY, True)
    add_text(slide, 0.80, 0.80, 11.75, 0.24,
             "One row per panel country, grouped by region · cell shading scales with each column's maximum",
             10.5, MUTED)
    add_text(slide, 0.80, 1.09, 11.75, 0.21,
             "Realignments = coded episodes E001–E073 · Disruptions = output collapse, sustained deceleration, or hyperinflation",
             8.5, MUTED)
    add_text(slide, 0.80, 1.32, 11.75, 0.20,
             "Accelerations = sustained take-offs (HPR-style filter)", 8.5, MUTED)
    region_colors = {"Latin America": TEAL, "Europe": NAVY, "Post-Soviet": BURGUNDY, "East Asia": WARM_GRAY}
    legend_x = [1.62, 4.38, 7.14, 9.90]
    for x, region in zip(legend_x, region_order):
        count = int((table["region"] == region).sum())
        add_rect(slide, x, 1.64, 0.16, 0.12, region_colors[region])
        add_text(slide, x + 0.24, 1.57, 2.40, 0.25, f"{region}  ({count})", 9.5, NAVY)
    slide.shapes.add_picture(str(GENERATED / "country_table.png"), Inches(0.60), Inches(1.91),
                             width=Inches(12.12), height=Inches(4.72))
    add_line(slide, 0.62, 6.77, 12.09)
    add_text(slide, 0.62, 6.88, 11.80, 0.31,
             "Sources: data_clean/{countries, episodes, disruption_episodes, acceleration_episodes}.csv · Egypt & Yugoslavia calibration-only · China excluded by design",
             7.8, MUTED)
    add_page_number(slide, 10)

    slide = new_slide(prs)
    add_header(slide, 11, "Empirical design", "The empirical design uses three complementary tests")
    layers = [
        (0.68, "01", "Descriptive event\nscreen", "Done —preliminary",
         "Compare growth and discontinuity rates across event cells."),
        (4.74, "02", "Panel models", "Next",
         "Use country and year fixed effects for domestic and external events."),
        (8.80, "03", "Matched cases and\nprocess tracing", "Next",
         "Trace events, capability flows, and outcomes; double-code a subset."),
    ]
    for index, (x, number, heading, status, body) in enumerate(layers):
        add_rect(slide, x, 1.70, 3.83, 3.93, WARM_GRAY)
        add_rect(slide, x, 1.70, 3.83, 0.065, TEAL if index == 0 else NAVY)
        add_text(slide, x + 0.24, 1.98, 0.52, 0.36, number, 18,
                 TEAL if index == 0 else BURGUNDY, True)
        add_text(slide, x + 0.24, 2.52, 3.35, 0.95, heading, 21, NAVY, True, line_spacing=0.97)
        add_text(slide, x + 0.24, 3.59, 3.35, 0.35, status, 16,
                 TEAL if index == 0 else MUTED, True)
        add_line(slide, x + 0.24, 4.12, 3.35, "C9C7C2")
        add_text(slide, x + 0.24, 4.32, 3.35, 1.03, body, 16.5, MUTED, line_spacing=1.02)
    add_banner(slide, 5.96, "This talk reports Layer 1 · Empirical model on the next slide",
               height=0.66, size=15.5)
    add_page_number(slide, 11)

    slide = new_slide(prs)
    add_header(slide, 12, "Empirical model", "The panel model separates domestic and international events")
    add_rect(slide, 0.68, 1.58, 11.95, 1.45, WARM_GRAY)
    slide.shapes.add_picture(str(GENERATED / "empirical_model.png"), Inches(0.92), Inches(1.63),
                             width=Inches(11.47), height=Inches(1.05))
    add_text(slide, 0.92, 2.70, 11.47, 0.25,
             "H1: β₃ = 0  ·  H2: β₁ < 0, β₂ > 0  ·  H3: domestic × realignment",
             15.5, NAVY, True, align=PP_ALIGN.CENTER)
    cards = [(0.68, "OUTCOME & TERMS"), (4.74, "DOMESTIC EVENTS"), (8.80, "EXTERNAL EVENTS & X")]
    for x, heading in cards:
        add_rect(slide, x, 3.20, 3.83, 3.02, WARM_GRAY)
        add_text(slide, x + 0.22, 3.36, 3.39, 0.30, heading, 14.5, NAVY, True)
        add_line(slide, x + 0.22, 3.76, 3.39, "C9C7C2")
    add_text(slide, 0.90, 3.91, 3.39, 0.55, "gᵢₜ: annual real GDP-per-capita growth.", 15.5, NAVY)
    add_text(slide, 0.90, 4.55, 3.39, 0.38, "αᵢ: stable country traits.", 15.5, NAVY)
    add_text(slide, 0.90, 5.08, 3.39, 0.48, "λₜ: common year shocks.", 15.5, NAVY)
    add_text(slide, 0.90, 5.65, 3.39, 0.38, "εᵢₜ: unobserved factors.", 15.5, NAVY)
    add_text(slide, 4.96, 3.89, 3.39, 0.55, "1 = event year; 0 = other years.", 15.5, MUTED)
    add_text(slide, 4.96, 4.48, 3.39, 0.34, "Turnover: new leader.", 15.5, NAVY)
    add_text(slide, 4.96, 4.91, 3.39, 0.34, "Regime: new rules.", 15.5, NAVY)
    add_text(slide, 4.96, 5.35, 3.39, 0.78,
             "PowerStructure: ≥2 of 4 power dimensions change within 3 years.", 15.5, NAVY)
    add_text(slide, 9.02, 3.88, 3.39, 0.78,
             "Severance: 1 if ≥2 ties end within 3 years; 0 otherwise.", 15.5, NAVY)
    add_text(slide, 9.02, 4.70, 3.39, 0.62,
             "Entry: 1 if ≥2 ties begin; H2 uses richer entry.", 15.5, NAVY)
    add_text(slide, 9.02, 5.38, 3.39, 0.76,
             "Xᵢₜ: oil rents (% GDP), population, investment (% GDP).", 15.5, NAVY)
    add_text(slide, 0.68, 6.42, 11.95, 0.30,
             "Event lags · Binary models: disruption (5 years), acceleration onset (8 years)",
             14, MUTED, align=PP_ALIGN.CENTER)
    add_page_number(slide, 12)

    slide = new_slide(prs)
    add_header(slide, 13, "Preliminary results", "Effects of GDP-growth before and after realignment",
               "GDP-pct-change relative to the previous year from t-5 to t+5 from realignment episode")
    slide.shapes.add_picture(str(GENERATED / "event_time.png"), Inches(0.62), Inches(1.93),
                             width=Inches(12.09), height=Inches(4.21))
    add_line(slide, 0.68, 6.23, 11.95)
    add_text(slide, 0.68, 6.35, 11.95, 0.58,
             "SUBSAMPLES • 23 severance and 23 richer-entry episodes; paired transitions included. Annual means use available observations at each event year: 21–23 for severance and 23 for richer entry; missing annual growth changes mean composition. Preliminary, descriptive, non-causal.",
             9.3, MUTED, line_spacing=1.02)
    add_page_number(slide, 13)

    slide = new_slide(prs)
    add_rect(slide, 0.62, 0.36, 0.055, 0.50, BURGUNDY)
    add_text(slide, 0.80, 0.34, 11.85, 0.46,
             "Five-year growth after realignment and in comparison periods", 24, NAVY, True)
    add_text(slide, 0.80, 0.91, 11.85, 0.28,
             "46 realignment episodes and 46 sampled comparison periods; interval-start coding, 1960–2019",
             12, MUTED)
    slide.shapes.add_picture(str(GENERATED / "episode_histogram.png"), Inches(0.68), Inches(1.35),
                             width=Inches(11.95), height=Inches(4.61))
    add_line(slide, 0.68, 6.10, 11.95)
    add_text(slide, 0.68, 6.23, 11.95, 0.70,
             "PRELIMINARY • Descriptive, non-causal outcomes. Gray bars: reproducible random sample of 46 from the 2,119 no-realignment/no-domestic-event country-years with complete five-year growth (seed 20261119). Colored bars: all 23 severance and 23 richer-entry episodes, including three paired transitions appearing in both series. Growth uses t+1–t+5.",
             9.0, MUTED, line_spacing=1.02)
    add_page_number(slide, 14)

    slide = new_slide(prs)
    add_header(slide, 15, "Preliminary results",
               "Five-year growth is lower after severance and higher after richer entry")
    add_text(slide, 0.68, 1.60, 11.95, 0.36,
             "Mean annual real GDP-per-capita growth, years 1–5 after interval start", 16, MUTED)
    slide.shapes.add_picture(str(GENERATED / "results_growth.png"), Inches(0.68), Inches(1.95),
                             width=Inches(11.95), height=Inches(3.37))
    add_line(slide, 0.68, 5.48, 11.95)
    add_text(slide, 0.68, 5.62, 11.95, 0.86,
             "SUBSAMPLES • Severance and richer entry: unpaired interval-start observations; all domestic classifications included; N=20 each. No realignment/no turnover: no observed domestic event and complete t+1–t+5 growth; full N=2,119 pool used for slide 14’s random 46-period comparison sample (seed 20261119). Preliminary, descriptive, non-causal.",
             9.2, MUTED, line_spacing=1.02)
    add_text(slide, 0.68, 6.61, 11.95, 0.26, "preliminary", 12, NAVY, True, align=PP_ALIGN.CENTER)
    add_page_number(slide, 15)

    slide = new_slide(prs)
    add_rect(slide, 0.62, 0.36, 0.055, 0.50, BURGUNDY)
    add_text(slide, 0.80, 0.34, 11.85, 0.46,
             "Five-year growth with and without leader turnover", 24, NAVY, True)
    add_text(slide, 0.80, 0.91, 11.85, 0.28,
             "No realignment in either group; interval-start coding, 1960–2019", 12, MUTED)
    slide.shapes.add_picture(str(GENERATED / "turnover_histogram.png"), Inches(0.68), Inches(1.35),
                             width=Inches(11.95), height=Inches(4.61))
    add_line(slide, 0.68, 6.10, 11.95)
    add_text(slide, 0.68, 6.23, 11.95, 0.70,
             "PRELIMINARY • Descriptive, non-causal outcomes. Baseline: all 2,119 no-realignment/no-domestic-event country-years with complete growth. Turnover only: 417 leader-turnover observations with no realignment, no formal regime change, known absence of power/apparatus transformation, and complete growth. Bars show within-group percentages in common 2.5-point bins; growth uses t+1–t+5.",
             9.0, MUTED, line_spacing=1.02)
    add_page_number(slide, 16)

    slide = new_slide(prs)
    add_header(slide, 17, "Preliminary results", "Turnover-only growth is near baseline")
    add_text(slide, 0.68, 1.50, 11.95, 0.36,
             "Five-year forward real GDP-per-capita growth by event group; interval-start coding",
             15, MUTED)
    slide.shapes.add_picture(str(GENERATED / "results_four_group_growth.png"), Inches(0.68), Inches(1.86),
                             width=Inches(11.95), height=Inches(3.16))
    add_rect(slide, 0.68, 5.15, 11.95, 0.46, LIGHT_TEAL)
    add_rect(slide, 0.68, 5.15, 0.07, 0.46, TEAL)
    add_text(slide, 0.94, 5.22, 11.43, 0.30,
             f"Acceleration onset: {results['h1']['baseline_acceleration']:.1f}% baseline; {results['h1']['turnover_acceleration']:.1f}% turnover only.",
             14.5, TEAL, True, align=PP_ALIGN.CENTER)
    add_line(slide, 0.68, 5.76, 11.95)
    add_text(slide, 0.68, 5.87, 11.95, 0.84,
             f"SUBSAMPLES • Baseline: no realignment/no observed domestic event, complete growth, N=2,119. Turnover only: no realignment, leader turnover, no formal regime change, known absence of power/apparatus transformation, complete growth, N=417. Severance and richer entry: unpaired interval-start observations, all domestic classifications included, N=20 each. Growth uses t+1–t+5. Acceleration onset uses separate valid samples: N={results['h1']['baseline_acceleration_n']:,} baseline and N={results['h1']['turnover_acceleration_n']} turnover only. Preliminary, descriptive, non-causal.",
             8.9, MUTED, line_spacing=1.0)
    add_text(slide, 0.68, 6.77, 11.95, 0.22, "preliminary", 11.5, NAVY, True, align=PP_ALIGN.CENTER)
    add_page_number(slide, 17)

    slide = new_slide(prs)
    add_header(slide, 18, "Preliminary results", "Turnover-only growth and disruption are near baseline")
    add_text(slide, 0.68, 1.50, 11.95, 0.36,
             "No realignment; turnover-only excludes formal regime change; interval-start coding",
             15, MUTED)
    slide.shapes.add_picture(str(GENERATED / "results_growth_disruption.png"), Inches(0.68), Inches(1.86),
                             width=Inches(11.95), height=Inches(3.16))
    add_rect(slide, 0.68, 5.15, 11.95, 0.46, LIGHT_TEAL)
    add_rect(slide, 0.68, 5.15, 0.07, 0.46, TEAL)
    add_text(slide, 0.94, 5.22, 11.43, 0.30,
             f"Acceleration onset: {results['h1']['baseline_acceleration']:.1f}% baseline; {results['h1']['turnover_acceleration']:.1f}% turnover only.",
             14.5, TEAL, True, align=PP_ALIGN.CENTER)
    add_line(slide, 0.68, 5.76, 11.95)
    add_text(slide, 0.68, 5.87, 11.95, 0.84,
             f"SUBSAMPLES • Both panels compare two no-realignment groups: no observed domestic event and strict turnover only; turnover only excludes formal regime change and requires known absence of power/apparatus transformation. Growth requires complete t+1–t+5 values: N=2,119 baseline and N=417 turnover only. Disruption uses outcome-specific valid samples: N=2,262 baseline and N=417 turnover only. Acceleration onset uses N={results['h1']['baseline_acceleration_n']:,} baseline and N={results['h1']['turnover_acceleration_n']} turnover only. Preliminary, descriptive, non-causal.",
             8.9, MUTED, line_spacing=1.0)
    add_text(slide, 0.68, 6.77, 11.95, 0.22, "preliminary", 11.5, NAVY, True, align=PP_ALIGN.CENTER)
    add_page_number(slide, 18)

    slide = new_slide(prs)
    add_header(slide, 19, "Robustness and limitations", "Three limitations guide the next stage")
    add_text(slide, 1.54, 1.61, 4.35, 0.30, "LIMITATION", 14, MUTED, True)
    add_text(slide, 6.54, 1.61, 5.55, 0.30, "NEXT STEP", 14, MUTED, True)
    limitations = [
        (2.02, "01", "Endogeneity",
         "Examine other possible domestic indicators for robustness checks e.g. ruling-party alignment."),
        (3.37, "02", "Sample selection", "Either broaden the sample or narrow it down further."),
        (4.72, "03", "Explanatory variables refinement", "Same as L1"),
    ]
    for y, number, limitation, remedy in limitations:
        add_rect(slide, 0.68, y, 11.95, 1.13, WARM_GRAY)
        add_rect(slide, 0.68, y, 0.06, 1.13, BURGUNDY)
        add_text(slide, 0.94, y + 0.35, 0.43, 0.34, number, 17, BURGUNDY, True)
        add_text(slide, 1.54, y + 0.15, 4.48, 0.82, limitation, 18, NAVY, True,
                 valign=MSO_ANCHOR.MIDDLE)
        add_text(slide, 6.54, y + 0.13, 5.62, 0.86, remedy, 16, NAVY,
                 valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_banner(slide, 6.10, "Anomalous cases remain in the data; open coding judgments remain documented.",
               height=0.54, size=14.5)
    add_page_number(slide, 19)

    slide = new_slide(prs)
    add_header(slide, 20, "Conclusion", "The project links domestic political change to international position")
    conclusion = [
        (1.65, "QUESTION", "Which domestic and international changes coincide with major economic discontinuities?"),
        (2.88, "EVIDENCE", "Start-date associations match H2; H1 is near baseline for growth and disruption, with an acceleration qualification."),
        (4.11, "CONTRIBUTION", "A replicable event taxonomy and a comparative test of domestic power and international position."),
    ]
    for index, (y, label, statement) in enumerate(conclusion):
        add_rect(slide, 0.68, y, 11.95, 1.00, WARM_GRAY)
        add_rect(slide, 0.68, y, 0.06, 1.00, TEAL if index == 1 else BURGUNDY)
        add_text(slide, 0.96, y + 0.32, 1.72, 0.34, label, 14.5, NAVY, True)
        add_text(slide, 2.82, y + 0.12, 9.40, 0.76, statement, 18.5, NAVY,
                 valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_banner(slide, 5.52,
               "International realignment matters when it changes the material capabilities available to the state.",
               height=1.04, size=21)
    add_page_number(slide, 20)

    if len(prs.slides) != 20:
        raise AssertionError("Expected 20 slides")
    prs.save(OUTPUT)


def validate_output():
    with zipfile.ZipFile(OUTPUT) as archive:
        bad_file = archive.testzip()
        if bad_file:
            raise ValueError(f"Corrupt PPTX member: {bad_file}")
    check = Presentation(OUTPUT)
    if len(check.slides) != 20:
        raise ValueError("Saved presentation has the wrong slide count")
    tolerance = Inches(0.02)
    for index, slide in enumerate(check.slides, start=1):
        page_numbers = [
            shape for shape in slide.shapes
            if shape.has_text_frame and shape.text_frame.text.strip() == str(index)
            and shape.top > Inches(6.9)
        ]
        if len(page_numbers) != 1:
            raise ValueError(f"Expected one page number on slide {index}, found {len(page_numbers)}")
        for shape in slide.shapes:
            if shape.left < -tolerance or shape.top < -tolerance:
                raise ValueError(f"Negative shape position on slide {index}")
            if shape.left + shape.width > check.slide_width + tolerance:
                raise ValueError(f"Shape exceeds right edge on slide {index}")
            if shape.top + shape.height > check.slide_height + tolerance:
                raise ValueError(f"Shape exceeds bottom edge on slide {index}")
            if shape.shape_type == 13:
                continue
            if shape.has_text_frame:
                for paragraph in shape.text_frame.paragraphs:
                    for run in paragraph.runs:
                        if run.font.name not in (None, FONT):
                            raise ValueError(f"Unexpected font on slide {index}")
    xml = zipfile.ZipFile(OUTPUT)
    all_xml = "".join(
        xml.read(name).decode("utf-8", errors="ignore")
        for name in xml.namelist() if name.startswith("ppt/slides/slide") and name.endswith(".xml")
    )
    for color in [NAVY, BURGUNDY, TEAL, WARM_GRAY, WHITE]:
        if color not in all_xml:
            raise ValueError(f"Palette color {color} missing from deck")
    print(f"Validated {OUTPUT.relative_to(ROOT)}: 20 slides, valid package, bounds, fonts, and palette")


def main():
    results, table, region_order = prepare_graphics()
    build_deck(results, table, region_order)
    validate_output()


if __name__ == "__main__":
    main()
