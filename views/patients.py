import pandas as pd
import plotly.express as px
import streamlit as st

from common import COLORS, NAMES, PLAIN, patients, style
from features import MARKERS

df = patients()
st.title("590 patients, three groups")
st.write("Pick a marker to see how far apart the groups are. The scale is logarithmic because a few patients have very high values.")
marker = st.segmented_control("Marker", MARKERS, default="plasma_CA19_9", format_func=NAMES.get) or "plasma_CA19_9"
shown = df.dropna(subset=[marker])
shown = shown[shown[marker] > 0]
fig = px.strip(shown, x=marker, y="Group", color="Group", color_discrete_map=COLORS, log_x=True, category_orders={"Group": list(COLORS)}, stripmode="overlay")
fig.update_traces(marker=dict(size=7, opacity=.45), jitter=.9)
for i, group in enumerate(reversed(COLORS)):  # plotly counts rows from the bottom
    mid = shown.loc[shown["Group"] == group, marker].median()
    fig.add_shape(type="line", x0=mid, x1=mid, y0=i - .42, y1=i + .42, line=dict(color="#33202A", width=4), yref="y", xref="x")
fig.update_layout(showlegend=False, title=f"{NAMES[marker]}, {len(shown)} patients")
fig.update_xaxes(title="")
fig.update_yaxes(title="")
st.plotly_chart(style(fig, 400), width="stretch", config=PLAIN)
st.caption("The dark line is the median of each group.")

left, right = st.columns(2, gap="large")
with left:
    fig = px.histogram(df, x="age", color="Group", barmode="overlay", opacity=.55, nbins=24, color_discrete_map=COLORS, title="Age")
    fig.update_layout(legend=dict(orientation="h", y=-.2, title=""), yaxis_title="Patients", xaxis_title="")
    st.plotly_chart(style(fig, 380), width="stretch", config=PLAIN)
with right:
    corr = df[["age", *MARKERS]].corr("spearman").rename(index=NAMES, columns=NAMES)
    fig = px.imshow(corr, text_auto=".1f", color_continuous_scale=["#1F6B5C", "#FFF7FA", "#A3154F"], zmin=-1, zmax=1, title="Which values move together")
    fig.update_layout(coloraxis_showscale=False)
    st.plotly_chart(style(fig, 380), width="stretch", config=PLAIN)

st.subheader("Summary")
summary = df.groupby("Group")[["age", *MARKERS]].median().T.rename(index=NAMES)[list(COLORS)]
summary["Not measured"] = [int(df[c].isna().sum()) for c in ["age", *MARKERS]]
st.dataframe(summary.style.format("{:.2f}", subset=list(COLORS)), width="stretch")
st.caption("Median of each group.")
