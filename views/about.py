import streamlit as st

from common import HERE

left, right = st.columns([2, 1], gap="large")
with left:
    st.title("About the project")
    st.markdown("""Pancreatic cancer is usually found late, because it gives few early signs. Debernardi and colleagues measured proteins in urine to see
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
[Code on GitHub](https://github.com/hananggg3332-boop/Pancreatic-cancer-model)""")
right.image(str(HERE / "pancreas.jpeg"))
