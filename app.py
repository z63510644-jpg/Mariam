import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Smart Diabetes Risk Assistant", page_icon="🩺", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
.stApp { background: #F4F5F7; }
.block-container { max-width: 1180px; padding-top: 2rem; padding-bottom: 2rem; }
h1 { color: #2563EB; font-weight: 800; letter-spacing: -0.6px; }
.subtitle { color: #70757A; margin-top: -12px; margin-bottom: 24px; }
div[data-testid="stMetric"] { background: white; border: 1px solid #E5E7EB; padding: 16px; border-radius: 14px; }
.result-card { background: white; border: 1px solid #E5E7EB; border-radius: 16px; padding: 22px; margin-bottom: 14px; }
div.stButton > button, div.stDownloadButton > button { border-radius: 10px; font-weight: 700; min-height: 44px; }
</style>
""", unsafe_allow_html=True)

GREEN, ORANGE, RED = "#16865B", "#C77712", "#C43D4B"

def classify(data):
    """Transparent educational point system; not a validated clinical calculator."""
    bmi = data["weight"] / ((data["height"] / 100) ** 2)
    score, factors, notes = 0, [], []
    if data["age"] >= 45:
        score += 1
        factors.append("Age 45 or older (+1)")
    if bmi >= 30:
        score += 2
        factors.append("BMI in obesity range (+2)")
    elif bmi >= 25:
        score += 1
        factors.append("BMI in overweight range (+1)")
    if data["fasting"]:
        if data["glucose"] >= 126:
            score += 3
            factors.append("Fasting glucose at/above 126 mg/dL (+3)")
            notes.append("A fasting glucose result at or above 126 mg/dL can be in the diabetes range. A healthcare professional must confirm the result with appropriate testing.")
        elif data["glucose"] >= 100:
            score += 2
            factors.append("Fasting glucose 100–125 mg/dL (+2)")
            notes.append("A fasting glucose result of 100–125 mg/dL can be in the prediabetes range; discuss it with a healthcare professional.")
    else:
        notes.append("The glucose value was not marked as fasting, so it was not included in the educational score. Fasting thresholds should not be applied to a non-fasting reading.")
    if data["family"] == "Yes":
        score += 1
        factors.append("Family history (+1)")
    if data["activity"] == "Low":
        score += 1
        factors.append("Low physical activity (+1)")
    if data["eating"] == "Needs improvement":
        score += 1
        factors.append("Eating habits selected as needing improvement (+1)")
    if score <= 1:
        level, color = "LOW INDICATOR", GREEN
        advice = ["Continue balanced eating habits and regular activity.", "Keep up with routine preventive healthcare.", "Discuss personal screening needs during regular checkups."]
    elif score <= 3:
        level, color = "MODERATE INDICATOR", ORANGE
        advice = ["Consider discussing diabetes screening with a healthcare professional.", "Build a sustainable routine of physical activity.", "Choose balanced meals and seek support for healthy habits."]
    else:
        level, color = "HIGH INDICATOR", RED
        advice = ["Arrange a discussion with a healthcare professional about screening.", "Ask whether repeat or confirmatory blood tests are appropriate.", "Avoid interpreting this score as a diagnosis."]
    if not factors:
        factors = ["No points were added by the selected inputs."]
    return {"bmi": bmi, "score": score, "level": level, "color": color, "factors": factors, "advice": advice, "notes": notes}

def make_report(data, result):
    lines = [
        "SMART DIABETES RISK ASSISTANT", "EDUCATIONAL SCREENING REPORT", "=" * 54,
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", "", "INPUT SUMMARY",
        f"Age: {data['age']:.0f} years", f"Height: {data['height']:.1f} cm",
        f"Weight: {data['weight']:.1f} kg", f"BMI: {result['bmi']:.1f}",
        f"Glucose: {data['glucose']:.1f} mg/dL", f"Marked as fasting: {'Yes' if data['fasting'] else 'No'}",
        f"Family history: {data['family']}", f"Physical activity: {data['activity']}",
        f"Eating habits: {data['eating']}", "", "EDUCATIONAL INDICATOR",
        f"Score: {result['score']} points", f"Category: {result['level']}", "", "FACTORS",
    ]
    lines.extend(f"- {item}" for item in result["factors"])
    lines.extend(["", "SUGGESTED NEXT STEPS"])
    lines.extend(f"- {item}" for item in result["advice"])
    if result["notes"]:
        lines.extend(["", "GLUCOSE NOTES"])
        lines.extend(f"- {item}" for item in result["notes"])
    lines.extend(["", "=" * 54, "Educational use only. This score is not a validated probability", "or a medical diagnosis and cannot replace professional care."])
    return "\n".join(lines)

st.title("🩺 Smart Diabetes Risk Assistant")
st.markdown('<p class="subtitle">Interactive, rule-based diabetes risk indicator analysis</p>', unsafe_allow_html=True)
left, right = st.columns([1, 1.08], gap="large")
with left:
    st.markdown('<div class="result-card">', unsafe_allow_html=True)
    st.subheader("Patient Information")
    with st.form("patient_form"):
        c1, c2 = st.columns(2)
        with c1:
            age = st.number_input("Age (years)", min_value=1, max_value=120, value=30)
            height = st.number_input("Height (cm)", min_value=80.0, max_value=230.0, value=170.0, step=0.5)
        with c2:
            weight = st.number_input("Weight (kg)", min_value=10.0, max_value=350.0, value=70.0, step=0.5)
            glucose = st.number_input("Glucose (mg/dL)", min_value=20.0, max_value=600.0, value=95.0, step=1.0)
        fasting = st.checkbox("Glucose reading was taken after at least 8 hours fasting", value=True)
        family = st.selectbox("Family history of diabetes", ["No", "Yes"])
        activity = st.selectbox("Physical activity", ["Moderate", "Low", "High"])
        eating = st.selectbox("Eating habits", ["Healthy", "Needs improvement"])
        submitted = st.form_submit_button("ANALYZE RISK", use_container_width=True, type="primary")
    st.markdown('</div>', unsafe_allow_html=True)
    st.caption("This is a transparent educational point system. It does not estimate a medically validated probability.")
with right:
    st.markdown('<div class="result-card">', unsafe_allow_html=True)
    st.subheader("Analysis Results")
    if submitted:
        data = {"age": age, "height": height, "weight": weight, "glucose": glucose, "fasting": fasting, "family": family, "activity": activity, "eating": eating}
        result = classify(data)
        st.markdown(f"<h2 style='color:{result['color']}; margin-bottom:0'>{result['level']}</h2>", unsafe_allow_html=True)
        m1, m2 = st.columns(2)
        m1.metric("BMI", f"{result['bmi']:.1f}")
        m2.metric("Educational score", f"{result['score']} points")
        st.progress(min(result["score"] / 8, 1.0), text="Illustrative score scale (points, not a percentage)")
        st.markdown("**Factors contributing to the score**")
        for item in result["factors"]:
            st.write(f"• {item}")
        st.markdown("**Suggested next steps**")
        for item in result["advice"]:
            st.write(f"• {item}")
        if result["notes"]:
            st.warning("Important glucose notes")
            for item in result["notes"]:
                st.write(f"• {item}")
        st.download_button("⬇️ Download Report", data=make_report(data, result), file_name="diabetes_educational_report.txt", mime="text/plain", use_container_width=True)
    else:
        st.info("Enter the information and select **ANALYZE RISK** to view the result.")
        st.metric("BMI", "—")
        st.metric("Educational score", "—")
    st.markdown('</div>', unsafe_allow_html=True)
st.divider()
st.caption("Educational tool only — not a medical diagnosis. The scoring rules are illustrative and are not a clinically validated risk calculator. Seek professional medical advice for interpretation of glucose results.")
