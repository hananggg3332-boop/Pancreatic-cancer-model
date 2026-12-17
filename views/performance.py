import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from common import GROUPS, PLAIN, metrics, style

data = metrics()
test, stages = data["test"], data["stages"]
models = pd.DataFrame(data["models"])
best = models.iloc[0]

st.title("It finds most cancers, and misses half of the earliest")
st.write(f"Over repeated checks on all 590 patients, the model found {best['Cancer found at 90% specificity']:.0%} of the cancers while giving a false alarm to 1 in 10 people without cancer.")

left, right = st.columns(2, gap="large")
with left:
    share = {s: found / total * 100 for s, (found, total) in stages.items()}
    fig = go.Figure(go.Bar(x=[f"Stage {s}" for s in share], y=list(share.values()), marker_color=["#E58BB0", "#C94B83", "#B3246B", "#A3154F"],
                           text=[f"{f} of {t}" for f, t in stages.values()], textposition="outside", cliponaxis=False))
    fig.update_yaxes(range=[0, 112], title="Cancers found (%)")
    fig.update_layout(title="Cancers found, by stage")
    st.plotly_chart(style(fig, 400), width="stretch", config=PLAIN)
    st.caption("Every patient was scored by a model that had not seen them. Stage I has only 16 patients, so its number is rough.")
with right:
    fpr, tpr = test["roc"]
    fig = go.Figure([go.Scatter(x=[0, 1], y=[0, 1], mode="lines", line=dict(color="#CDB5C1", dash="dash"), hoverinfo="skip"),
                     go.Scatter(x=fpr, y=tpr, mode="lines", line=dict(color="#A3154F", width=4), hovertemplate="False alarms %{x:.0%}<br>Cancers found %{y:.0%}<extra></extra>"),
                     go.Scatter(x=[1 - test["specificity"]], y=[test["sensitivity"]], mode="markers", marker=dict(size=16, color="#33202A"), hovertemplate="Alarm level<extra></extra>")])
    fig.update_xaxes(title="False alarms", tickformat=".0%")
    fig.update_yaxes(title="Cancers found", tickformat=".0%")
    fig.update_layout(title=f"Test on {test['n']} patients, AUC {test['auc']:.2f}", showlegend=False)
    st.plotly_chart(style(fig, 400), width="stretch", config=PLAIN)
    (tn, fp), (fn, tp) = test["cancer_matrix"]
    st.caption(f"The dot is the alarm level. At that level the test part gave {tp} of {tp + fn} cancers found and {fp} false alarms among {tn + fp} others. "
               f"This is one lucky or unlucky draw. The repeated checks, AUC {best['Cancer AUC']:.2f}, are the number to trust.")

st.subheader("Six models on the same patients")
st.dataframe(models.style.format({"Cancer AUC": "{:.3f}", "Cancer found at 90% specificity": "{:.1%}", "Three-group accuracy": "{:.1%}", "Three-group F1": "{:.3f}"}),
             hide_index=True, width="stretch")
st.write("Gradient boosting was chosen because it has the best cancer score and works when CA19-9 or REG1A was not measured. The random forest is equally good at naming the group.")

left, right = st.columns(2, gap="large")
with left:
    labels = list(GROUPS.values())
    fig = go.Figure(go.Heatmap(z=test["group_matrix"], x=labels, y=labels, text=test["group_matrix"], texttemplate="%{text}", textfont_size=20,
                               colorscale=[[0, "#FFF0F5"], [1, "#A3154F"]], showscale=False, hovertemplate="Real: %{y}<br>Model: %{x}<br>%{z} patients<extra></extra>"))
    fig.update_yaxes(autorange="reversed", title="Real group")
    fig.update_xaxes(title="Model answer")
    fig.update_layout(title=f"Naming the group, {test['group_accuracy']:.0%} correct")
    st.plotly_chart(style(fig, 400), width="stretch", config=PLAIN)
with right:
    checks = data["checks"]
    st.markdown(f"""#### Checks against fooling ourselves
- **One hospital only.** Every healthy sample came from one centre, so a model could learn the centre and not the disease. Inside that centre the AUC is {checks['one_site_auc']:.2f}, so this is not what drives the score.
- **Without the blood test.** The AUC is {checks['auc_without_ca19_9']:.2f} for patients with no CA19-9, and {checks['auc_with_ca19_9']:.2f} for the others.
- **Which tests were ordered.** CA19-9 was measured more often in cancer patients. The model gets no separate signal for a missing test, though it can still learn a little from the gap.
- **Healthy and benign** are the hard pair. Most mistakes in the table are between these two.""")
