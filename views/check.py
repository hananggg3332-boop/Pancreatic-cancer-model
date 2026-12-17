import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from common import COLORS, GROUPS, PLAIN, group_name, models, patients, style, test_patients, value_name
from features import INPUTS, OPTIONAL, make_features
from lang import t

m, people = models(), patients()
healthy = people[people["diagnosis"] == 1]
level = m["alarm_level"]
# The units are the ones used in the study file
UNITS = {"plasma_CA19_9": "U/ml", "creatinine": "mg/ml", "LYVE1": "ng/ml", "REG1B": "ng/ml", "TFF1": "ng/ml", "REG1A": "ng/ml"}


def fill(group):
    """Puts a random test patient of this group in the form."""
    row = test_patients().query("diagnosis == @group").sample(1).iloc[0]
    for name in INPUTS:
        value = row[name]
        st.session_state[f"in_{name}"] = None if pd.isna(value) else value if name == "sex" else int(value) if name == "age" else float(value)
    st.session_state["real"] = (row["sample_id"], int(row["diagnosis"]), None if pd.isna(row["stage"]) else row["stage"])


def edited():
    st.session_state["real"] = None


if "in_age" not in st.session_state:
    for name in INPUTS:
        st.session_state[f"in_{name}"] = "F" if name == "sex" else int(healthy[name].median()) if name == "age" else round(float(healthy[name].median()), 3)

st.title(t("Screen a urine sample for pancreatic cancer risk", "فحص عينة بول لتقدير خطر سرطان البنكرياس"))
st.write(t("The model reads proteins in urine, with age, sex and the CA19-9 blood test when there is one.", "يقرأ النموذج بروتينات في البول مع العمر والنوع وتحليل الدم CA19-9 إن وُجد."))

form, result = st.columns([1, 1.15], gap="large")
with form:
    st.write(t("Try a real patient the model never saw:", "جرّب مريضًا حقيقيًا لم يره النموذج:"))
    for column, (group, label) in zip(st.columns(3), GROUPS.items()):
        column.button(t(label.replace("Pancreatic cancer", "Cancer").replace(" disease", ""), {1: "سليم", 2: "مرض حميد", 3: "سرطان"}[group]), key=f"try_{group}", on_click=fill, args=(group,), width="stretch")
    a, b = st.columns(2)
    a.number_input(t("Age", "العمر"), 18, 100, key="in_age", on_change=edited)
    b.radio(t("Sex", "النوع"), ["F", "M"], key="in_sex", horizontal=True, format_func={"F": t("Female", "أنثى"), "M": t("Male", "ذكر")}.get, on_change=edited)
    boxes = st.columns(2)
    for i, name in enumerate(UNITS):
        boxes[i % 2].number_input(f"{value_name(name)}, {UNITS[name]}", min_value=0.0, key=f"in_{name}", format="%g", on_change=edited,
                                  placeholder=t("Not measured", "لم يُقَس") if name in OPTIONAL else t("Needed", "مطلوب"),
                                  help=t("Leave empty if it was not measured.", "اتركه فارغًا إذا لم يُقَس.") if name in OPTIONAL else None)

values = {name: st.session_state[f"in_{name}"] for name in INPUTS}
missing = [value_name(n) for n, v in values.items() if v is None and n not in OPTIONAL]
if missing or values["creatinine"] == 0:
    result.info(t("Fill in ", "أدخل ") + t(", ", "، ").join(missing or [t("a creatinine value above 0", "قيمة كرياتينين أكبر من 0")]) + t(" to see the result.", " لعرض النتيجة."))
    st.stop()

row = pd.DataFrame([values])
score = lambda r: float(m["screen"].predict_proba(make_features(r))[0, 1])
risk = score(row)
chances = m["group"].predict_proba(make_features(row))[0]
high = risk >= level

with result:
    st.markdown(f"""<div class="result {'high' if high else 'low'}"><b>{t('Above the alarm level', 'أعلى من مستوى الإنذار') if high else t('Below the alarm level', 'أقل من مستوى الإنذار')}</b>
<p>{t('In the study, this pattern was more common in patients with cancer. It calls for a proper medical examination.', 'في الدراسة، كان هذا النمط أكثر شيوعًا لدى مرضى السرطان. يحتاج الأمر إلى فحص طبي متكامل.') if high else
    t('This pattern was more common in people without cancer. A low score does not rule cancer out.', 'كان هذا النمط أكثر شيوعًا لدى غير المصابين بالسرطان. الدرجة المنخفضة لا تنفي وجود السرطان.')}</p></div>
<div class="scale"><div class="bar" style="background:linear-gradient(90deg,#BFE0D6 0 {level * 100}%,#F0B9D0 {level * 100}% 100%)"></div>
<div class="level" style="left:{level * 100}%"><span>{t('Alarm level', 'مستوى الإنذار')}</span></div><div class="you" style="left:{min(max(risk * 100, 2), 98)}%"></div></div>""", unsafe_allow_html=True)
    st.caption(t(f"Model score {risk:.2f}. The alarm level is {level:.2f}, set so that about 9 in 10 people without cancer stay below it.", f"درجة النموذج {risk:.2f}. مستوى الإنذار {level:.2f}، وقد اختير بحيث يبقى تحته نحو 9 من كل 10 أشخاص غير مصابين بالسرطان."))

    real = st.session_state.get("real")
    if real:
        stage = t(f", stage {real[2]}", f"، المرحلة {real[2]}") if real[2] else ""
        right = high == (real[1] == 3)
        (st.success if right else st.warning)(t(f"Real diagnosis of patient {real[0]}: {GROUPS[real[1]].lower()}{stage}. ", f"التشخيص الحقيقي للمريض {real[0]}: {group_name(GROUPS[real[1]])}{stage}. ") + (t("The model got it right.", "إجابة النموذج صحيحة.") if right else t("The model got it wrong.", "إجابة النموذج خاطئة.")))

    fig = go.Figure(go.Bar(x=chances * 100, y=[group_name(g) for g in GROUPS.values()], orientation="h", marker_color=list(COLORS.values()),
                           text=[f"{c:.0%}" for c in chances], textposition="outside", cliponaxis=False))
    fig.update_xaxes(range=[0, 112], visible=False)
    fig.update_yaxes(autorange="reversed")
    fig.update_layout(title=t("Which group it looks most like", "المجموعة الأقرب للعينة"))
    st.plotly_chart(style(fig, 210), width="stretch", config=PLAIN)

st.subheader(t("What pushed the score", "ما الذي أثّر في الدرجة"))
st.write(t("Each bar swaps one value for the typical healthy one. A bar to the right means that this value raised the score.", "كل عمود يستبدل قيمة واحدة بالقيمة المعتادة للشخص السليم. العمود المتجه إلى اليمين يعني أن هذه القيمة رفعت الدرجة."))
effect = {}
for name in INPUTS:
    if values[name] is None or name == "sex":
        continue
    effect[name] = risk - score(row.assign(**{name: float(healthy[name].median())}))
order = sorted(effect, key=lambda n: abs(effect[n]))
fig = go.Figure(go.Bar(x=[effect[n] for n in order], y=[value_name(n) for n in order], orientation="h", marker_color=["#A3154F" if effect[n] > 0 else "#1F6B5C" for n in order],
                       hovertemplate="%{y}: %{x:+.2f}<extra></extra>"))
reach = max([abs(v) for v in effect.values()] + [.1]) * 1.15
fig.update_xaxes(range=[-reach, reach], title=t("Change in the score", "التغير في الدرجة"))
fig.add_vline(x=0, line_color="#33202A")
st.plotly_chart(style(fig, 330), width="stretch", config=PLAIN)
