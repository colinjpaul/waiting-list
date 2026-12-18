"""The Waiting List: Dash app (Layer 3).

Run it:   python app.py      then open http://127.0.0.1:8050

Shape of the app (one tab per SQL question):
    Longest waits   <- sql/s3_long_waits_by_specialty.sql   (U2)
    Trend           <- sql/s4_monthly_trend.sql             (U3)
    Cork hospitals  <- sql/s5_cork_hospitals.sql            (U4)

Rule for this app: no number is worked out here. Every number comes from a
saved .sql file via waiting_list.db.run_sql(). The tests use the same
function, so the W4 test can check that the screen matches the SQL.

Every element a test needs gets a data-testid (Layer 4 uses get_by_test_id).

Right now each tab shows a placeholder. U1-U4 replace them. Colin writes those.
"""
from dash import Dash, dcc, html

# from waiting_list.db import connect, run_sql   # U1: uncomment once T1 is done

app = Dash(__name__, title="The Waiting List")


def placeholder(step, query):
    """What a tab shows until its step is built."""
    return html.P(
        f"Coming in {step}: built from sql/{query}.sql",
        **{"data-testid": f"placeholder-{step.lower()}"},
    )


def longest_waits_tab():
    # U2: run s3_long_waits_by_specialty and show it.
    # Ideas: a dash_table / html.Table of the rows, or a horizontal bar chart (dcc.Graph).
    # Give the table or chart data-testid="longest-waits-table" so W4 can find it.
    return placeholder("U2", "s3_long_waits_by_specialty")


def trend_tab():
    # U3: run s4_monthly_trend and show it as a line chart, plus the latest change.
    return placeholder("U3", "s4_monthly_trend")


def cork_tab():
    # U4: run s5_cork_hospitals and show one card per Cork hospital.
    return placeholder("U4", "s5_cork_hospitals")


app.layout = html.Div(
    [
        html.H1("The Waiting List", **{"data-testid": "page-title"}),
        html.P(
            "Irish public hospital outpatient waiting lists (NTPF open data)",
            **{"data-testid": "page-subtitle"},
        ),
        dcc.Tabs(
            id="tabs",
            value="longest",
            children=[
                dcc.Tab(label="Longest waits", value="longest", id="tab-longest",
                        children=html.Div(longest_waits_tab(), **{"data-testid": "panel-longest"})),
                dcc.Tab(label="Trend", value="trend", id="tab-trend",
                        children=html.Div(trend_tab(), **{"data-testid": "panel-trend"})),
                dcc.Tab(label="Cork hospitals", value="cork", id="tab-cork",
                        children=html.Div(cork_tab(), **{"data-testid": "panel-cork"})),
            ],
        ),
    ],
    style={"maxWidth": "960px", "margin": "0 auto", "fontFamily": "sans-serif"},
)


if __name__ == "__main__":
    app.run(debug=True, port=8050)
