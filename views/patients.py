import pandas as pd
import plotly.express as px
import streamlit as st

from common import COLORS, NAMES, PLAIN, group_name, patients, style, value_name
from features import MARKERS
from lang import t

df = patients()
df["Group"] = df["Group"].map(group_name)
COLORS = {group_name(g): c for g, c in COLORS.items()}
st.title(t("590 patients, three groups", "590 مريضًا في ثلاث مجموعات"))
st.write(t("Pick a marker to see how far apart the groups are. The scale is logarithmic because a few patients have very high values.", "اختر مؤشرًا لترى مدى التباعد بين المجموعات. المقياس لوغاريتمي لأن قيم بعض المرضى مرتفعة جدًا."))
marker = st.segmented_control(t("Marker", "المؤشر"), MARKERS, default="plasma_CA19_9", format_func=value_name, key="marker") or "plasma_CA19_9"
shown = df.dropna(subset=[marker])
shown = shown[shown[marker] > 0]
fig = px.strip(shown, x=marker, y="Group", color="Group", color_discrete_map=COLORS, log_x=True, category_orders={"Group": list(COLORS)}, stripmode="overlay")
fig.update_traces(marker=dict(size=7, opacity=.45), jitter=.9)
for i, group in enumerate(reversed(COLORS)):  # plotly counts rows from the bottom
    mid = shown.loc[shown["Group"] == group, marker].median()
    fig.add_shape(type="line", x0=mid, x1=mid, y0=i - .42, y1=i + .42, line=dict(color="#33202A", width=4), yref="y", xref="x")
fig.update_layout(showlegend=False, title=t(f"{NAMES[marker]}, {len(shown)} patients", f"{value_name(marker)}، {len(shown)} مريضًا"))
fig.update_xaxes(title="")
fig.update_yaxes(title="")
st.plotly_chart(style(fig, 400), width="stretch", config=PLAIN)
st.caption(t("The dark line is the median of each group.", "الخط الداكن هو وسيط كل مجموعة."))

left, right = st.columns(2, gap="large")
with left:
    fig = px.histogram(df, x="age", color="Group", barmode="overlay", opacity=.55, nbins=24, color_discrete_map=COLORS, title=t("Age", "العمر"))
    fig.update_layout(legend=dict(orientation="h", y=-.2, title=""), yaxis_title=t("Patients", "عدد المرضى"), xaxis_title="")
    st.plotly_chart(style(fig, 380), width="stretch", config=PLAIN)
with right:
    corr = df[["age", *MARKERS]].corr("spearman").rename(index=value_name, columns=value_name)
    fig = px.imshow(corr, text_auto=".1f", color_continuous_scale=["#1F6B5C", "#FFF7FA", "#A3154F"], zmin=-1, zmax=1, title=t("Which values move together", "القيم التي تتغير معًا"))
    fig.update_layout(coloraxis_showscale=False)
    st.plotly_chart(style(fig, 380), width="stretch", config=PLAIN)

st.subheader(t("Summary", "ملخص"))
summary = df.groupby("Group")[["age", *MARKERS]].median().T.rename(index=value_name)[list(COLORS)]
summary[t("Not measured", "لم يُقَس")] = [int(df[c].isna().sum()) for c in ["age", *MARKERS]]
st.dataframe(summary.style.format("{:.2f}", subset=list(COLORS)), width="stretch")
st.caption(t("Median of each group.", "وسيط كل مجموعة."))
