import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Smart Diabetes Risk Assistant",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------
# Language and page state
# -----------------------------
if "language" not in st.session_state:
    st.session_state.language = "English"
if "page" not in st.session_state:
    st.session_state.page = "input"
if "analysis_data" not in st.session_state:
    st.session_state.analysis_data = None
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

LANG = st.session_state.language
AR = LANG == "العربية"

T = {
    "en": {
        "app": "Smart Diabetes Risk Assistant",
        "tagline": "A clear, educational overview of diabetes-related risk factors.",
        "input_tab": "1 · Patient input",
        "results_tab": "2 · Results dashboard",
        "input_title": "Patient information",
        "input_desc": "Enter the available information, then run the educational assessment.",
        "age": "Age (years)", "height": "Height (cm)", "weight": "Weight (kg)",
        "glucose": "Blood glucose (mg/dL)",
        "fasting": "This glucose reading was taken after at least 8 hours of fasting",
        "family": "Family history of diabetes",
        "activity": "Physical activity level",
        "eating": "Eating habits",
        "yes": "Yes", "no": "No",
        "low": "Low", "moderate": "Moderate", "high": "High",
        "healthy": "Generally balanced", "needs": "Needs improvement",
        "analyze": "Analyze and view results", "reset": "Clear form",
        "disclaimer_short": "Educational use only. This tool does not diagnose diabetes or calculate a clinically validated probability.",
        "results_title": "Results dashboard",
        "no_result": "No assessment is available yet. Complete the patient form first.",
        "go_input": "Back to patient input",
        "indicator": "Educational indicator",
        "bmi": "BMI", "score": "Educational score",
        "points": "points", "scale": "Illustrative points scale — not a percentage",
        "factors": "Factors contributing to the score",
        "advice": "Suggested next steps",
        "notes": "Important glucose notes",
        "download": "Download report",
        "generated": "Generated",
        "category_low": "LOW INDICATOR",
        "category_mid": "MODERATE INDICATOR",
        "category_high": "HIGH INDICATOR",
        "factor_age": "Age 45 or older (+1)",
        "factor_bmi_obese": "BMI in obesity range (+2)",
        "factor_bmi_over": "BMI in overweight range (+1)",
        "factor_glucose_high": "Fasting glucose at/above 126 mg/dL (+3)",
        "factor_glucose_mid": "Fasting glucose 100–125 mg/dL (+2)",
        "factor_family": "Family history (+1)",
        "factor_activity": "Low physical activity (+1)",
        "factor_eating": "Eating habits marked as needing improvement (+1)",
        "factor_none": "No points were added by the selected inputs.",
        "note_high": "A fasting glucose result at or above 126 mg/dL can be in the diabetes range. A healthcare professional must confirm the result with appropriate testing.",
        "note_mid": "A fasting glucose result of 100–125 mg/dL can be in the prediabetes range; discuss it with a healthcare professional.",
        "note_nonfast": "The glucose value was not marked as fasting, so it was not included in the educational score. Fasting thresholds should not be applied to a non-fasting reading.",
        "advice_low": [
            "Continue balanced eating habits and regular activity.",
            "Keep up with routine preventive healthcare.",
            "Discuss personal screening needs during regular checkups.",
        ],
        "advice_mid": [
            "Consider discussing diabetes screening with a healthcare professional.",
            "Build a sustainable routine of physical activity.",
            "Choose balanced meals and seek support for healthy habits.",
        ],
        "advice_high": [
            "Arrange a discussion with a healthcare professional about screening.",
            "Ask whether repeat or confirmatory blood tests are appropriate.",
            "Do not interpret this score as a diagnosis.",
        ],
        "footer": "Educational tool only — not a medical diagnosis. The scoring rules are illustrative and are not a clinically validated risk calculator. Seek professional medical advice for interpretation of glucose results.",
        "report_title": "SMART DIABETES RISK ASSISTANT",
        "report_subtitle": "EDUCATIONAL SCREENING REPORT",
        "report_inputs": "INPUT SUMMARY",
        "report_results": "EDUCATIONAL INDICATOR",
        "report_factors": "FACTORS",
        "report_advice": "SUGGESTED NEXT STEPS",
        "report_notes": "GLUCOSE NOTES",
        "report_age": "Age", "report_height": "Height", "report_weight": "Weight",
        "report_glucose": "Glucose", "report_fasting": "Fasting reading",
        "report_family": "Family history", "report_activity": "Physical activity",
        "report_eating": "Eating habits", "report_bmi": "BMI",
        "report_points": "Score", "report_category": "Category",
        "report_yes": "Yes", "report_no": "No",
        "report_disclaimer": "Educational use only. This score is not a validated probability or a medical diagnosis and cannot replace professional care.",
    },
    "ar": {
        "app": "المساعد الذكي لمؤشرات خطر السكري",
        "tagline": "نظرة تعليمية واضحة على العوامل المرتبطة بخطر الإصابة بالسكري.",
        "input_tab": "١ · إدخال البيانات",
        "results_tab": "٢ · لوحة النتائج",
        "input_title": "بيانات الحالة",
        "input_desc": "أدخل البيانات المتاحة، ثم ابدأ التقييم التعليمي.",
        "age": "العمر (سنة)", "height": "الطول (سم)", "weight": "الوزن (كجم)",
        "glucose": "مستوى سكر الدم (mg/dL)",
        "fasting": "تم قياس السكر بعد صيام ٨ ساعات على الأقل",
        "family": "هل يوجد تاريخ عائلي للإصابة بالسكري؟",
        "activity": "مستوى النشاط البدني",
        "eating": "العادات الغذائية",
        "yes": "نعم", "no": "لا",
        "low": "منخفض", "moderate": "متوسط", "high": "مرتفع",
        "healthy": "متوازنة بشكل عام", "needs": "تحتاج إلى تحسين",
        "analyze": "حلّل واعرض النتائج", "reset": "مسح البيانات",
        "disclaimer_short": "لأغراض تعليمية فقط. لا تشخّص هذه الأداة مرض السكري ولا تحسب احتمالًا طبيًا معتمدًا.",
        "results_title": "لوحة النتائج",
        "no_result": "لا توجد نتيجة حتى الآن. أكمل إدخال البيانات أولًا.",
        "go_input": "العودة إلى إدخال البيانات",
        "indicator": "المؤشر التعليمي",
        "bmi": "مؤشر كتلة الجسم", "score": "النقاط التعليمية",
        "points": "نقطة", "scale": "مقياس توضيحي بالنقاط — وليس نسبة مئوية",
        "factors": "العوامل المؤثرة في النقاط",
        "advice": "خطوات مقترحة",
        "notes": "ملاحظات مهمة عن مستوى السكر",
        "download": "تحميل التقرير",
        "generated": "تاريخ الإنشاء",
        "category_low": "مؤشر منخفض",
        "category_mid": "مؤشر متوسط",
        "category_high": "مؤشر مرتفع",
        "factor_age": "العمر ٤٥ سنة أو أكثر (+1)",
        "factor_bmi_obese": "مؤشر كتلة الجسم ضمن نطاق السمنة (+2)",
        "factor_bmi_over": "مؤشر كتلة الجسم ضمن نطاق زيادة الوزن (+1)",
        "factor_glucose_high": "سكر صائم ١٢٦ mg/dL أو أكثر (+3)",
        "factor_glucose_mid": "سكر صائم من ١٠٠ إلى ١٢٥ mg/dL (+2)",
        "factor_family": "وجود تاريخ عائلي (+1)",
        "factor_activity": "انخفاض النشاط البدني (+1)",
        "factor_eating": "العادات الغذائية تحتاج إلى تحسين (+1)",
        "factor_none": "لم تضف البيانات المختارة أي نقاط.",
        "note_high": "قد تقع قراءة السكر الصائم عند ١٢٦ mg/dL أو أكثر ضمن نطاق السكري. يجب تأكيد النتيجة لدى مختص باستخدام الفحوصات المناسبة.",
        "note_mid": "قد تقع قراءة السكر الصائم من ١٠٠ إلى ١٢٥ mg/dL ضمن نطاق ما قبل السكري؛ ناقش النتيجة مع مختص.",
        "note_nonfast": "لم يتم تحديد القراءة على أنها أثناء الصيام، لذلك لم تدخل في النقاط التعليمية. لا ينبغي تطبيق حدود السكر الصائم على قراءة غير صائمة.",
        "advice_low": [
            "استمر في العادات الغذائية المتوازنة والنشاط البدني المنتظم.",
            "حافظ على المتابعة الصحية الوقائية الدورية.",
            "ناقش احتياجات الفحص المناسبة لك خلال الزيارات الدورية.",
        ],
        "advice_mid": [
            "ناقش إمكانية إجراء فحص للسكري مع مختص رعاية صحية.",
            "كوّن روتينًا مستدامًا للنشاط البدني.",
            "اختر وجبات متوازنة واطلب الدعم لتطوير العادات الصحية.",
        ],
        "advice_high": [
            "رتّب مناقشة مع مختص رعاية صحية حول الفحوصات المناسبة.",
            "اسأل عما إذا كانت هناك حاجة إلى إعادة التحليل أو فحوصات تأكيدية.",
            "لا تعتبر هذه النقاط تشخيصًا طبيًا.",
        ],
        "footer": "أداة تعليمية فقط وليست تشخيصًا طبيًا. القواعد المستخدمة توضيحية وليست حاسبة مخاطر معتمدة سريريًا. استشر مختصًا لتفسير نتائج السكر.",
        "report_title": "المساعد الذكي لمؤشرات خطر السكري",
        "report_subtitle": "تقرير تقييم تعليمي",
        "report_inputs": "ملخص البيانات",
        "report_results": "المؤشر التعليمي",
        "report_factors": "العوامل",
        "report_advice": "الخطوات المقترحة",
        "report_notes": "ملاحظات مستوى السكر",
        "report_age": "العمر", "report_height": "الطول", "report_weight": "الوزن",
        "report_glucose": "مستوى السكر", "report_fasting": "القراءة أثناء الصيام",
        "report_family": "التاريخ العائلي", "report_activity": "النشاط البدني",
        "report_eating": "العادات الغذائية", "report_bmi": "مؤشر كتلة الجسم",
        "report_points": "النقاط", "report_category": "التصنيف",
        "report_yes": "نعم", "report_no": "لا",
        "report_disclaimer": "لأغراض تعليمية فقط. هذه النقاط ليست احتمالًا طبيًا معتمدًا ولا تشخيصًا، ولا تغني عن الرعاية الطبية المتخصصة.",
    },
}
tr = T["ar" if AR else "en"]

def classify(data):
    """Transparent educational point system; not a validated clinical calculator."""
    bmi = data["weight"] / ((data["height"] / 100) ** 2)
    score, factors = 0, []
    if data["age"] >= 45:
        score += 1
        factors.append(tr["factor_age"])
    if bmi >= 30:
        score += 2
        factors.append(tr["factor_bmi_obese"])
    elif bmi >= 25:
        score += 1
        factors.append(tr["factor_bmi_over"])
    if data["fasting"]:
        if data["glucose"] >= 126:
            score += 3
            factors.append(tr["factor_glucose_high"])
        elif data["glucose"] >= 100:
            score += 2
            factors.append(tr["factor_glucose_mid"])
    if data["family"] == "Yes":
        score += 1
        factors.append(tr["factor_family"])
    if data["activity"] == "Low":
        score += 1
        factors.append(tr["factor_activity"])
    if data["eating"] == "Needs improvement":
        score += 1
        factors.append(tr["factor_eating"])
    if not factors:
        factors = [tr["factor_none"]]
    return {"bmi": bmi, "score": score, "factors": factors}


# -----------------------------
# Styling: RTL is applied to the full interface in Arabic mode.
# -----------------------------
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700;800&display=swap');
    .stApp {{ background: #F4F6F8; }}
    .block-container {{ max-width: 1120px; padding-top: 1.5rem; padding-bottom: 2.5rem; }}
    html, body, [class*="css"] {{ font-family: {'Cairo' if AR else 'Inter'}, sans-serif; }}
    h1, h2, h3 {{ letter-spacing: -0.4px; }}
    h1 {{ color: #173F35; font-weight: 800; }}
    .hero {{ background: linear-gradient(120deg,#173F35,#2E6655); color:white; padding:26px 30px; border-radius:20px; margin: 8px 0 22px; }}
    .hero h1 {{ color:white; margin:0; font-size: clamp(1.5rem,3vw,2.15rem); }}
    .hero p {{ color:#E3EEE9; margin:7px 0 0; }}
    .panel {{ background:white; border:1px solid #E4EAE7; border-radius:18px; padding:22px 24px; }}
    div[data-testid="stMetric"] {{ background:#F8FAF9; border:1px solid #E6ECE8; padding:16px; border-radius:14px; }}
    div.stButton > button, div.stDownloadButton > button, div[data-testid="stFormSubmitButton"] button {{ border-radius:11px; min-height:45px; font-weight:700; }}
    .step {{ color:#557066; font-size:.88rem; font-weight:700; margin-bottom:6px; }}
    .result-pill {{ border-radius:14px; padding:17px 20px; font-size:1.35rem; font-weight:800; margin: 8px 0 18px; }}
    [data-testid="stAppViewContainer"] {{ direction: {'rtl' if AR else 'ltr'}; }}
    [data-testid="stHeader"] {{ direction: {'rtl' if AR else 'ltr'}; }}
    [data-testid="stMarkdownContainer"], [data-testid="stWidgetLabel"], .stSelectbox, .stNumberInput, .stCheckbox {{ text-align: {'right' if AR else 'left'}; }}
    {'.stRadio, .stSelectbox, .stNumberInput, .stCheckbox, .stButton, .stDownloadButton { direction: rtl; }' if AR else ''}
    </style>
    """,
    unsafe_allow_html=True,
)

# Top bar and language selector
top_a, top_b = st.columns([5, 1.2])
with top_a:
    st.markdown(f"<div class='hero'><h1>🩺 {tr['app']}</h1><p>{tr['tagline']}</p></div>", unsafe_allow_html=True)
with top_b:
    st.write("")
    st.write("")
    chosen_lang = st.selectbox(
        "Language / اللغة",
        ["English", "العربية"],
        index=0 if LANG == "English" else 1,
        label_visibility="collapsed",
        key="language_picker",
    )
    if chosen_lang != st.session_state.language:
        st.session_state.language = chosen_lang
        st.rerun()

# Two explicit dashboard destinations
nav1, nav2 = st.columns(2)
with nav1:
    if st.button(tr["input_tab"], use_container_width=True, type="primary" if st.session_state.page == "input" else "secondary"):
        st.session_state.page = "input"
        st.rerun()
with nav2:
    if st.button(tr["results_tab"], use_container_width=True, type="primary" if st.session_state.page == "results" else "secondary"):
        st.session_state.page = "results"
        st.rerun()

st.divider()

# -----------------------------
# Dashboard 1: Input
# -----------------------------
if st.session_state.page == "input":
    st.markdown(f"<div class='step'>{tr['input_tab']}</div>", unsafe_allow_html=True)
    st.header(tr["input_title"])
    st.caption(tr["input_desc"])

    with st.container(border=True):
        with st.form("patient_form", clear_on_submit=False):
            c1, c2 = st.columns(2)
            with c1:
                age = st.number_input(tr["age"], min_value=1, max_value=120, value=30, step=1)
                height = st.number_input(tr["height"], min_value=80.0, max_value=230.0, value=170.0, step=0.5)
                family = st.selectbox(tr["family"], [tr["no"], tr["yes"]])
                activity_options = [tr["moderate"], tr["low"], tr["high"]]
                activity_label = st.selectbox(tr["activity"], activity_options, index=0)
            with c2:
                weight = st.number_input(tr["weight"], min_value=10.0, max_value=350.0, value=70.0, step=0.5)
                glucose = st.number_input(tr["glucose"], min_value=20.0, max_value=600.0, value=95.0, step=1.0)
                eating_options = [tr["healthy"], tr["needs"]]
                eating_label = st.selectbox(tr["eating"], eating_options, index=0)
                fasting = st.checkbox(tr["fasting"], value=True)

            submitted = st.form_submit_button(tr["analyze"], use_container_width=True, type="primary")

    if submitted:
        data = {
            "age": age, "height": height, "weight": weight, "glucose": glucose,
            "fasting": fasting,
            "family": "Yes" if family == tr["yes"] else "No",
            "activity": "Low" if activity_label == tr["low"] else ("High" if activity_label == tr["high"] else "Moderate"),
            "eating": "Needs improvement" if eating_label == tr["needs"] else "Healthy",
        }
        st.session_state.analysis_data = data
        st.session_state.analysis_result = classify(data)
        st.session_state.page = "results"
        st.rerun()

    st.info(tr["disclaimer_short"])

# -----------------------------
# Dashboard 2: Results
# -----------------------------
elif st.session_state.page == "results":
    st.markdown(f"<div class='step'>{tr['results_tab']}</div>", unsafe_allow_html=True)
    st.header(tr["results_title"])
    data = st.session_state.analysis_data
    result = st.session_state.analysis_result

    if not data or not result:
        st.info(tr["no_result"])
        if st.button(tr["go_input"], type="primary"):
            st.session_state.page = "input"
            st.rerun()
    else:
        if result["score"] <= 1:
            category, color, bg, advice_key = tr["category_low"], "#16865B", "#E8F5EF", "advice_low"
        elif result["score"] <= 3:
            category, color, bg, advice_key = tr["category_mid"], "#B87516", "#FFF4E2", "advice_mid"
        else:
            category, color, bg, advice_key = tr["category_high"], "#C43D4B", "#FCEBED", "advice_high"

        st.markdown(
            f"<div class='result-pill' style='background:{bg};color:{color};'>{tr['indicator']}: {category}</div>",
            unsafe_allow_html=True,
        )
        m1, m2 = st.columns(2)
        m1.metric(tr["bmi"], f"{result['bmi']:.1f}")
        m2.metric(tr["score"], f"{result['score']} {tr['points']}")
        st.progress(min(result["score"] / 8, 1.0), text=tr["scale"])

        left, right = st.columns(2, gap="large")
        with left:
            with st.container(border=True):
                st.subheader(tr["factors"])
                for item in result["factors"]:
                    st.write(f"• {item}")
        with right:
            with st.container(border=True):
                st.subheader(tr["advice"])
                for item in tr[advice_key]:
                    st.write(f"• {item}")

        notes = []
        if data["fasting"] and data["glucose"] >= 126:
            notes.append(tr["note_high"])
        elif data["fasting"] and data["glucose"] >= 100:
            notes.append(tr["note_mid"])
        elif not data["fasting"]:
            notes.append(tr["note_nonfast"])
        if notes:
            with st.container(border=True):
                st.subheader(tr["notes"])
                for note in notes:
                    st.warning(note)

        # Report follows the currently selected language.
        report_lines = [
            tr["report_title"], tr["report_subtitle"], "=" * 52,
            f"{tr['generated']}: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
            "", tr["report_inputs"],
            f"{tr['report_age']}: {data['age']} ",
            f"{tr['report_height']}: {data['height']:.1f} cm",
            f"{tr['report_weight']}: {data['weight']:.1f} kg",
            f"{tr['report_bmi']}: {result['bmi']:.1f}",
            f"{tr['report_glucose']}: {data['glucose']:.1f} mg/dL",
            f"{tr['report_fasting']}: {tr['report_yes'] if data['fasting'] else tr['report_no']}",
            f"{tr['report_family']}: {tr['report_yes'] if data['family'] == 'Yes' else tr['report_no']}",
            f"{tr['report_activity']}: {tr['low'] if data['activity'] == 'Low' else (tr['high'] if data['activity'] == 'High' else tr['moderate'])}",
            f"{tr['report_eating']}: {tr['needs'] if data['eating'] == 'Needs improvement' else tr['healthy']}",
            "", tr["report_results"], f"{tr['report_points']}: {result['score']} {tr['points']}",
            f"{tr['report_category']}: {category}", "", tr["report_factors"],
        ]
        report_lines.extend(f"- {x}" for x in result["factors"])
        report_lines.extend(["", tr["report_advice"]])
        report_lines.extend(f"- {x}" for x in tr[advice_key])
        if notes:
            report_lines.extend(["", tr["report_notes"]])
            report_lines.extend(f"- {x}" for x in notes)
        report_lines.extend(["", "=" * 52, tr["report_disclaimer"]])

        d1, d2 = st.columns([1, 1])
        with d1:
            st.download_button(
                tr["download"], data="\n".join(report_lines),
                file_name="diabetes_educational_report.txt", mime="text/plain",
                use_container_width=True,
            )
        with d2:
            if st.button(tr["go_input"], use_container_width=True):
                st.session_state.page = "input"
                st.rerun()

st.divider()
st.caption(tr["footer"])

