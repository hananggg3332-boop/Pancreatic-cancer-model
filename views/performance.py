import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from common import GROUPS, PLAIN, group_name, metrics, style
from lang import is_ar, rtl, t

AR_TABLE = {"Model": "النموذج", "Cancer AUC": "AUC للسرطان", "Cancer found at 90% specificity": "السرطان المكتشف عند نوعية 90%", "Three-group accuracy": "دقة المجموعات الثلاث",
            "Three-group F1": "F1 للمجموعات الثلاث", "Gradient boosting": "التعزيز المتدرج", "Random forest": "الغابة العشوائية",
            "Logistic regression": "الانحدار اللوجستي", "Decision tree": "شجرة القرار"}

data = metrics()
test, stages = data["test"], data["stages"]
models = pd.DataFrame(data["models"])
best = models.iloc[0]

st.title(t("It finds most cancers, and misses half of the earliest", "يكتشف معظم حالات السرطان، ويفوته نصف الحالات المبكرة"))
st.write(t(f"Over repeated checks on all 590 patients, the model found {best['Cancer found at 90% specificity']:.0%} of the cancers while giving a false alarm to 1 in 10 people without cancer.", f"في اختبارات متكررة على كل المرضى الـ 590، اكتشف النموذج {best['Cancer found at 90% specificity']:.0%} من حالات السرطان، مع إنذار خاطئ لواحد من كل 10 أشخاص غير مصابين."))

left, right = st.columns(2, gap="large")
with left:
    share = {s: found / total * 100 for s, (found, total) in stages.items()}
    fig = go.Figure(go.Bar(x=[t(f"Stage {s}", f"المرحلة {s}") for s in share], y=list(share.values()), marker_color=["#E58BB0", "#C94B83", "#B3246B", "#A3154F"],
                           text=[t(f"{f} of {t}", f"{f} من {n}") for f, n in stages.values()], textposition="outside", cliponaxis=False))
    fig.update_yaxes(range=[0, 112], title=t("Cancers found (%)", "الحالات المكتشفة (%)"))
    fig.update_layout(title=t("Cancers found, by stage", "الحالات المكتشفة حسب المرحلة"))
    st.plotly_chart(style(fig, 400), width="stretch", config=PLAIN)
    st.caption(t("Every patient was scored by a model that had not seen them. Stage I has only 16 patients, so its number is rough.", "كل مريض قيّمه نموذج لم يره من قبل. المرحلة الأولى بها 16 مريضًا فقط، لذلك رقمها تقريبي."))
with right:
    fpr, tpr = test["roc"]
    fig = go.Figure([go.Scatter(x=[0, 1], y=[0, 1], mode="lines", line=dict(color="#CDB5C1", dash="dash"), hoverinfo="skip"),
                     go.Scatter(x=fpr, y=tpr, mode="lines", line=dict(color="#A3154F", width=4), hovertemplate=t("False alarms %{x:.0%}<br>Cancers found %{y:.0%}<extra></extra>", "إنذارات خاطئة %{x:.0%}<br>حالات مكتشفة %{y:.0%}<extra></extra>")),
                     go.Scatter(x=[1 - test["specificity"]], y=[test["sensitivity"]], mode="markers", marker=dict(size=16, color="#33202A"), hovertemplate=t("Alarm level<extra></extra>", "مستوى الإنذار<extra></extra>"))])
    fig.update_xaxes(title=t("False alarms", "الإنذارات الخاطئة"), tickformat=".0%")
    fig.update_yaxes(title=t("Cancers found", "الحالات المكتشفة"), tickformat=".0%")
    fig.update_layout(title=t(f"Test on {test['n']} patients, AUC {test['auc']:.2f}", f"اختبار على {test['n']} مريضًا، AUC {test['auc']:.2f}"), showlegend=False)
    st.plotly_chart(style(fig, 400), width="stretch", config=PLAIN)
    (tn, fp), (fn, tp) = test["cancer_matrix"]
    st.caption(t(f"The dot is the alarm level. At that level the test part gave {tp} of {tp + fn} cancers found and {fp} false alarms among {tn + fp} others. "
                 f"This is one lucky or unlucky draw. The repeated checks, AUC {best['Cancer AUC']:.2f}, are the number to trust.",
                 f"النقطة هي مستوى الإنذار. عنده اكتُشفت {tp} من {tp + fn} حالة سرطان في جزء الاختبار، مع {fp} إنذارات خاطئة بين {tn + fp} شخصًا آخرين. "
                 f"هذه قسمة واحدة قد يكون فيها حظ. الرقم الأدق هو نتيجة الاختبارات المتكررة، AUC {best['Cancer AUC']:.2f}."))

st.subheader(t("Six models on the same patients", "ستة نماذج على نفس المرضى"))
shape = {"Cancer AUC": "{:.3f}", "Cancer found at 90% specificity": "{:.1%}", "Three-group accuracy": "{:.1%}", "Three-group F1": "{:.3f}"}
if is_ar():
    AR_TABLE = {k: rtl(v) for k, v in AR_TABLE.items()}
    models = models.replace({"Model": AR_TABLE}).rename(columns=AR_TABLE)
    shape = {AR_TABLE[k]: v for k, v in shape.items()}
st.dataframe(models.style.format(shape),
             hide_index=True, width="stretch")
st.write(t("Gradient boosting was chosen because it has the best cancer score and works when CA19-9 or REG1A was not measured. The random forest is equally good at naming the group.", "اخترنا التعزيز المتدرج لأنه الأفضل في اكتشاف السرطان، ويعمل حتى إذا لم يُقَس CA19-9 أو REG1A. والغابة العشوائية تعادله في تحديد المجموعة."))

left, right = st.columns(2, gap="large")
with left:
    labels = [group_name(g) for g in GROUPS.values()]
    fig = go.Figure(go.Heatmap(z=test["group_matrix"], x=labels, y=labels, text=test["group_matrix"], texttemplate="%{text}", textfont_size=20,
                               colorscale=[[0, "#FFF0F5"], [1, "#A3154F"]], showscale=False, hovertemplate=t("Real: %{y}<br>Model: %{x}<br>%{z} patients<extra></extra>", "الحقيقي: %{y}<br>النموذج: %{x}<br>%{z} مريضًا<extra></extra>")))
    fig.update_yaxes(autorange="reversed", title=t("Real group", "المجموعة الحقيقية"))
    fig.update_xaxes(title=t("Model answer", "إجابة النموذج"))
    fig.update_layout(title=t(f"Naming the group, {test['group_accuracy']:.0%} correct", f"تحديد المجموعة، {test['group_accuracy']:.0%} إجابات صحيحة"))
    st.plotly_chart(style(fig, 400), width="stretch", config=PLAIN)
with right:
    checks = data["checks"]
    st.markdown(t(f"""#### Checks against fooling ourselves
- **One hospital only.** Every healthy sample came from one centre, so a model could learn the centre and not the disease. Inside that centre the AUC is {checks['one_site_auc']:.2f}, so this is not what drives the score.
- **Without the blood test.** The AUC is {checks['auc_without_ca19_9']:.2f} for patients with no CA19-9, and {checks['auc_with_ca19_9']:.2f} for the others.
- **Which tests were ordered.** CA19-9 was measured more often in cancer patients. The model gets no separate signal for a missing test, though it can still learn a little from the gap.
- **Healthy and benign** are the hard pair. Most mistakes in the table are between these two.""", f"""#### كيف تأكدنا أننا لا نخدع أنفسنا
- **مستشفى واحد فقط.** كل العينات السليمة جاءت من مركز واحد، فقد يتعلم النموذج المركز بدل المرض. داخل هذا المركز وحده AUC هو {checks['one_site_auc']:.2f}، إذن ليس هذا هو سبب النتيجة.
- **من دون تحليل الدم.** AUC هو {checks['auc_without_ca19_9']:.2f} للمرضى الذين ليس لديهم CA19-9، و{checks['auc_with_ca19_9']:.2f} للباقين.
- **التحاليل المطلوبة.** قيس CA19-9 أكثر لدى مرضى السرطان. لا يحصل النموذج على إشارة منفصلة للتحليل الناقص، لكنه قد يتعلم قليلًا من غيابه.
- **السليم والمرض الحميد** هما الأصعب في التفريق. معظم الأخطاء في الجدول بينهما."""))
