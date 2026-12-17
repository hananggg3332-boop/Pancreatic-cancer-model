import streamlit as st

from common import HERE
from lang import t

left, right = st.columns([2, 1], gap="large")
with left:
    st.title(t("About the project", "عن المشروع"))
    st.markdown(t("""Pancreatic cancer is usually found late, because it gives few early signs. Debernardi and colleagues measured proteins in urine to see
whether a simple sample could point to it. This project trains models on their published data.

#### How it works
1. Marker values are put on a log scale, and the urine proteins are divided by creatinine to allow for diluted samples.
2. A screening model gives a cancer score. A second model names the closest group: healthy, benign disease or cancer.
3. The alarm level was set on the training patients only, then checked on 118 patients kept aside.

#### Limits
- One published study of 590 people, with no outside hospital to confirm the results.
- Cancer is far more common in this data than in real life, so in real screening most alarms would be false.
- Half of the stage I cancers are missed.

#### Data
[Debernardi et al. (2020), PLOS Medicine](https://doi.org/10.1371/journal.pmed.1003489)

#### Team
Hanan Dahi, buthaina-dev, mariamehap, unmoody2027-svg and a74801221-prog on GitHub. Data Mining project, Delta University.
[Code on GitHub](https://github.com/hananggg3332-boop/Pancreatic-cancer-model)""", """يُكتشف سرطان البنكرياس غالبًا في وقت متأخر لأن أعراضه المبكرة قليلة. قاس ديبيرناردي وزملاؤه بروتينات في البول
لمعرفة ما إذا كانت عينة بسيطة تشير إليه. يدرّب هذا المشروع نماذج على بياناتهم المنشورة.

#### كيف يعمل
1. تُحوَّل قيم المؤشرات إلى مقياس لوغاريتمي، وتُقسم بروتينات البول على الكرياتينين لمراعاة العينات المخففة.
2. يعطي نموذج الفحص درجة لاحتمال السرطان، ويحدد نموذج ثانٍ المجموعة الأقرب: سليم أو مرض حميد أو سرطان.
3. حُدد مستوى الإنذار من مرضى التدريب فقط، ثم اختُبر على 118 مريضًا لم يدخلوا في التدريب.

#### حدود النموذج
- دراسة منشورة واحدة على 590 شخصًا، من دون مستشفى آخر يؤكد النتائج.
- السرطان أكثر شيوعًا في هذه البيانات من الواقع، لذلك ستكون معظم الإنذارات في الفحص الحقيقي خاطئة.
- نصف حالات المرحلة الأولى لا يكتشفها النموذج.

#### البيانات
[Debernardi et al. (2020), PLOS Medicine](https://doi.org/10.1371/journal.pmed.1003489)

#### الفريق
حنان ضاحي، وbuthaina-dev، وmariamehap، وunmoody2027-svg، وa74801221-prog على GitHub. مشروع مادة التنقيب في البيانات، جامعة الدلتا.

[الكود على GitHub](https://github.com/hananggg3332-boop/Pancreatic-cancer-model)"""))
right.image(str(HERE / "pancreas.jpeg"))
