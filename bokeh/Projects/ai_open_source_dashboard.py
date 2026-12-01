from bokeh.io import curdoc
from bokeh.layouts import Spacer, column, row
from bokeh.models import Button, CustomJS, Div, HoverTool
from bokeh.plotting import figure


# =========================================================
# THEME
# =========================================================

PAGE_BG = "#f5f7fb"
CARD_BG = "#ffffff"

TEXT = "#111827"
MUTED = "#6b7280"
BORDER = "#e5e7eb"

BLUE = "#2563eb"
PURPLE = "#7c3aed"
GREEN = "#059669"
ORANGE = "#ea580c"
PINK = "#db2777"
CYAN = "#0891b2"


curdoc().title = "AI & Open Source — 2022–2026"


# =========================================================
# COMMON PLOT STYLING
# =========================================================

def style_plot(plot):
    plot.background_fill_color = CARD_BG
    plot.border_fill_color = CARD_BG
    plot.outline_line_color = BORDER

    plot.title.text_color = TEXT
    plot.title.text_font_size = "18px"
    plot.title.text_font_style = "bold"

    plot.xaxis.axis_line_color = BORDER
    plot.yaxis.axis_line_color = BORDER

    plot.xaxis.major_label_text_color = MUTED
    plot.yaxis.major_label_text_color = MUTED

    plot.xaxis.axis_label_text_color = TEXT
    plot.yaxis.axis_label_text_color = TEXT

    plot.xgrid.grid_line_color = None
    plot.ygrid.grid_line_color = "#eef2f7"

    plot.toolbar.logo = None

    return plot


def make_card(plot, description):
    return column(
        plot,
        Spacer(height=8),
        description,
        styles={
            "background-color": CARD_BG,
            "border": f"1px solid {BORDER}",
            "border-radius": "14px",
            "padding": "18px",
        },
        sizing_mode="stretch_width",
    )


# =========================================================
# 1. FIVE-YEAR TIMELINE
# =========================================================
#
# These are milestone events rather than a single comparable
# numeric series.
# =========================================================

timeline_years = [
    "2022",
    "2023",
    "2024",
    "2025",
    "2026",
]

timeline_text = [
    "Generative-AI /\nML experimentation\naccelerates",
    "≈1/3 of starred OSS\nprojects had a\nCopilot-using maintainer",
    "137K public\nGenAI projects",
    "1.13M+ public repos\nuse an LLM SDK",
    ">40% of PRs\nstarted with an agent",
]

timeline = figure(
    title="AI + Open Source — 2022 → 2026",
    x_range=timeline_years,
    y_range=(0, 1),
    height=420,
    sizing_mode="stretch_width",
    toolbar_location=None,
)

style_plot(timeline)

timeline.segment(
    x0=timeline_years[:-1],
    y0=[0.5] * 4,
    x1=timeline_years[1:],
    y1=[0.5] * 4,
    line_width=5,
    line_color="#bfdbfe",
)

# Bokeh 4.0-compatible marker API.
timeline.scatter(
    x=timeline_years,
    y=[0.5] * len(timeline_years),
    marker="circle",
    size=22,
    fill_color=BLUE,
    line_color="white",
    line_width=3,
)

timeline.text(
    x=timeline_years,
    y=[0.66] * len(timeline_years),
    text=timeline_text,
    text_align="center",
    text_baseline="bottom",
    text_color=TEXT,
    text_font_size="11px",
)

timeline.yaxis.visible = False
timeline.xgrid.visible = False
timeline.ygrid.visible = False

timeline_note = Div(
    text="""
    <b>Timeline:</b>
    GitHub's reporting shows a progression from generative-AI and
    machine-learning experimentation toward large-scale AI projects,
    LLM-powered applications, and agent-assisted software development.
    """,
)


# =========================================================
# 2. COPILOT ADOPTION
# =========================================================

copilot_years = [
    "2023",
    "2025",
]

copilot_values = [
    33,
    50,
]

copilot = figure(
    x_range=copilot_years,
    y_range=(0, 60),
    title="Copilot Adoption in Open Source",
    y_axis_label="Percent",
    height=420,
    sizing_mode="stretch_width",
    toolbar_location=None,
)

style_plot(copilot)

copilot.vbar(
    x=copilot_years,
    top=copilot_values,
    width=0.5,
    fill_color=PURPLE,
    line_color=None,
)

copilot.add_tools(
    HoverTool(
        tooltips=[
            ("Share", "@top%"),
        ],
    )
)

copilot_note = Div(
    text="""
    GitHub reported that almost one-third of starred open-source projects
    had a maintainer using GitHub Copilot in 2023. In 2025, that figure
    was reported as <b>50%</b> of open-source projects having at least
    one maintainer using Copilot.
    """,
)


# =========================================================
# 3. GENERATIVE AI PROJECTS
# =========================================================

genai_categories = [
    "Public GenAI\nprojects in 2024",
]

genai_values = [
    137_000,
]

genai = figure(
    x_range=genai_categories,
    title="Public Generative-AI Projects — 2024",
    y_axis_label="Projects",
    height=420,
    sizing_mode="stretch_width",
    toolbar_location=None,
)

style_plot(genai)

genai.vbar(
    x=genai_categories,
    top=genai_values,
    width=0.5,
    fill_color=CYAN,
    line_color=None,
)

genai.add_tools(
    HoverTool(
        tooltips=[
            ("Projects", "@top{0,0}"),
        ],
    )
)

genai_note = Div(
    text="""
    GitHub reported <b>137,000 public generative-AI projects</b> in 2024,
    with generative-AI development continuing to expand rapidly.
    """,
)


# =========================================================
# 4. LLM SDK ADOPTION
# =========================================================

sdk_categories = [
    "All public repos\nusing an LLM SDK",
    "Created in the\nlast 12 months",
]

sdk_values = [
    1_130_000,
    693_000,
]

sdk = figure(
    x_range=sdk_categories,
    title="LLM SDK Adoption — 2025",
    y_axis_label="Repositories",
    height=420,
    sizing_mode="stretch_width",
    toolbar_location=None,
)

style_plot(sdk)

sdk.vbar(
    x=sdk_categories,
    top=sdk_values,
    width=0.5,
    fill_color=GREEN,
    line_color=None,
)

sdk.add_tools(
    HoverTool(
        tooltips=[
            ("Repositories", "@top{0,0}"),
        ],
    )
)

sdk_note = Div(
    text="""
    By 2025, GitHub reported <b>1.13M+</b> public repositories
    importing an LLM SDK. More than <b>693K</b> were created
    during the previous 12 months.
    """,
)


# =========================================================
# 5. AI CONTRIBUTOR GROWTH
# =========================================================

contributor_months = [
    "Jan 2024",
    "Jan 2025",
    "May 2025",
    "Aug 2025",
]

contributor_values = [
    68_000,
    86_000,
    206_830,
    200_000,
]

contributors = figure(
    title="Monthly Contributors to Generative-AI Projects",
    x_range=contributor_months,
    y_axis_label="Distinct monthly contributors",
    height=420,
    sizing_mode="stretch_width",
    toolbar_location=None,
)

style_plot(contributors)

contributors.line(
    x=contributor_months,
    y=contributor_values,
    line_width=4,
    line_color=PINK,
)

# Bokeh 4.0-compatible marker API.
contributors.scatter(
    x=contributor_months,
    y=contributor_values,
    marker="circle",
    size=11,
    fill_color=PINK,
    line_color="white",
    line_width=2,
)

contributors.add_tools(
    HoverTool(
        tooltips=[
            ("Contributors", "@y{0,0}"),
        ],
    )
)

contributors_note = Div(
    text="""
    Monthly distinct contributors to generative-AI projects rose from
    about <b>68K</b> in January 2024 to <b>206,830</b> in May 2025,
    then stayed around 200K through the summer of 2025.
    """,
)


# =========================================================
# 6. GLOBAL CONTRIBUTIONS
# =========================================================

regions = [
    "United States",
    "India",
]

region_values = [
    12.8,
    5.0,
]

global_chart = figure(
    x_range=regions,
    title="Contributions to Generative-AI Repositories — 2025",
    y_axis_label="Millions of contributions",
    height=420,
    sizing_mode="stretch_width",
    toolbar_location=None,
)

style_plot(global_chart)

global_chart.vbar(
    x=regions,
    top=region_values,
    width=0.5,
    fill_color=ORANGE,
    line_color=None,
)

global_chart.add_tools(
    HoverTool(
        tooltips=[
            ("Contributions", "@top{0.0}M"),
        ],
    )
)

global_note = Div(
    text="""
    GitHub's 2025 data reported approximately <b>12.8M</b> contributions
    from the United States and about <b>5M</b> from India to
    generative-AI repositories.
    """,
)


# =========================================================
# 7. AGENT-STARTED PULL REQUESTS
# =========================================================

agent_months = [
    "March 2026",
    "September 2026",
]

# September was reported as >40%, so 40 is shown as
# a visual floor rather than an exact measurement.
agent_values = [
    17,
    40,
]

agents = figure(
    x_range=agent_months,
    y_range=(0, 50),
    title="Pull Requests Started With an Agent — 2026",
    y_axis_label="Share of PRs (%)",
    height=420,
    sizing_mode="stretch_width",
    toolbar_location=None,
)

style_plot(agents)

agents.vbar(
    x=agent_months,
    top=agent_values,
    width=0.5,
    fill_color=ORANGE,
    line_color=None,
)

agents.add_tools(
    HoverTool(
        tooltips=[
            ("Reported share", "@top%"),
        ],
    )
)

agents_note = Div(
    text="""
    GitHub reported that <b>17%</b> of pull requests started with an agent
    in March 2026 and <b>more than 40%</b> did so by September 2026.
    The September bar therefore represents the 40% floor.
    """,
)


# =========================================================
# 8. AI REPOSITORY ACTIVITY
# =========================================================

activity_years = [
    "2023",
    "2025",
]

activity_values = [
    301,
    0,
]

activity = figure(
    x_range=activity_years,
    title="Open-Source Activity Around the AI Shift",
    y_axis_label="Millions of contributions",
    height=420,
    sizing_mode="stretch_width",
    toolbar_location=None,
)

style_plot(activity)

activity.vbar(
    x=["2023"],
    top=[301],
    width=0.5,
    fill_color=BLUE,
    line_color=None,
)

activity_note = Div(
    text="""
    GitHub recorded <b>301M total contributions</b> to open-source
    projects in 2023. That year also marked the point when generative-AI
    projects entered GitHub's top 10 most popular projects.
    """,
)


# =========================================================
# VIEWS
# =========================================================

views = [
    make_card(timeline, timeline_note),
    make_card(copilot, copilot_note),
    make_card(genai, genai_note),
    make_card(sdk, sdk_note),
    make_card(contributors, contributors_note),
    make_card(global_chart, global_note),
    make_card(agents, agents_note),
    make_card(activity, activity_note),
]


# First plot visible.
for view in views[1:]:
    view.visible = False


# =========================================================
# BUTTONS
# =========================================================

button_labels = [
    "5-Year Timeline",
    "Copilot Adoption",
    "GenAI Projects",
    "LLM SDKs",
    "AI Contributors",
    "Global Contributions",
    "Agent PRs",
    "Open Source Activity",
]

buttons = []

for index, label in enumerate(button_labels):

    button = Button(
        label=label,
        button_type="primary",
        width=190,
        height=40,
    )

    callback = CustomJS(
        args={
            "target": views[index],
            "views": views,
        },
        code="""
        for (const view of views) {
            view.visible = false;
        }

        target.visible = true;
        """,
    )

    button.js_on_click(callback)

    buttons.append(button)


button_row_1 = row(
    *buttons[:4],
    sizing_mode="stretch_width",
)

button_row_2 = row(
    *buttons[4:],
    sizing_mode="stretch_width",
)


# =========================================================
# HEADER
# =========================================================

header = Div(
    text="""
    <div style="
        background: linear-gradient(135deg, #111827, #1e3a8a);
        color: white;
        padding: 28px;
        border-radius: 16px;
    ">
        <div style="
            font-size: 30px;
            font-weight: 700;
        ">
            AI & Open Source
        </div>

        <div style="
            margin-top: 8px;
            font-size: 15px;
            color: #dbeafe;
        ">
            How AI is changing open-source development
            from 2022 through 2026
        </div>

        <div style="
            margin-top: 14px;
            font-size: 13px;
            color: #bfdbfe;
        ">
            Select a visualization below.
        </div>
    </div>
    """,
    sizing_mode="stretch_width",
)


# =========================================================
# DATA NOTE
# =========================================================

data_note = Div(
    text="""
    <div style="
        background: #eff6ff;
        color: #1e3a8a;
        border: 1px solid #bfdbfe;
        border-radius: 10px;
        padding: 12px 16px;
        font-size: 12px;
        line-height: 1.5;
    ">
        <b>Data note:</b>
        GitHub reports use different measurement windows and definitions.
        The charts therefore should be interpreted individually rather
        than treated as one perfectly comparable five-year time series.
    </div>
    """,
    sizing_mode="stretch_width",
)


# =========================================================
# SOURCE NOTE
# =========================================================

source_note = Div(
    text="""
    <div style="
        color: #6b7280;
        font-size: 11px;
        padding-top: 8px;
    ">
        Source: GitHub Octoverse reports, 2022–2026.
        Built with Bokeh 4.0.
    </div>
    """,
    sizing_mode="stretch_width",
)


# =========================================================
# ROOT APP
# =========================================================

app = column(
    header,
    Spacer(height=12),
    data_note,
    Spacer(height=14),
    button_row_1,
    Spacer(height=8),
    button_row_2,
    Spacer(height=16),
    *views,
    Spacer(height=8),
    source_note,
    styles={
        "background-color": PAGE_BG,
        "padding": "24px",
    },
    sizing_mode="stretch_width",
)


curdoc().add_root(app)