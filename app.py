import streamlit as st
import joblib
import re
from datetime import datetime

# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="JobShield AI | Threat Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

model = joblib.load("jobshield_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")

if "history" not in st.session_state:
    st.session_state.history = []

if "result" not in st.session_state:
    st.session_state.result = None

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #09111F;
    color: #E8EEF7;
}

[data-testid="stSidebar"] {
    background: #101C2D;
    border-right: 1px solid #24344B;
}

[data-testid="stSidebar"] * {
    color: #DCE7F5;
}

.hero {
    padding: 30px;
    border: 1px solid #263A52;
    border-radius: 18px;
    background: linear-gradient(120deg, #14263B, #102C35);
    margin-bottom: 25px;
}

.hero h1 {
    color: #F2F7FC;
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #A8BACD;
    font-size: 15px;
}

.eyebrow {
    color: #54D6BD;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.section-title {
    color: #F0F5FA;
    font-size: 21px;
    font-weight: 700;
    margin: 22px 0 12px;
}

.info-card {
    background: #122035;
    border: 1px solid #263A52;
    border-radius: 14px;
    padding: 19px;
    min-height: 110px;
}

.info-card h3 {
    color: #91A7BF;
    font-size: 13px;
    margin: 0 0 12px;
}

.info-card p {
    color: #F3F7FC;
    font-size: 23px;
    font-weight: 700;
    margin: 0;
}

.result-card {
    background: #122035;
    border: 1px solid #2C435D;
    border-radius: 16px;
    padding: 25px;
    margin-top: 18px;
}

.small-muted {
    color: #91A7BF;
    font-size: 13px;
}

.stTextArea textarea {
    background: #101C2D !important;
    color: #F0F5FA !important;
    border: 1px solid #344B66 !important;
    border-radius: 12px !important;
}

.stButton > button {
    background: #43CDB4;
    color: #071923;
    border: none;
    border-radius: 10px;
    font-weight: 800;
    min-height: 48px;
}

.stButton > button:hover {
    background: #67E4CB;
    color: #071923;
    border: none;
}

hr {
    border-color: #263A52;
}
</style>
""", unsafe_allow_html=True)

# ---------------- INDICATOR CHECKS ----------------

def find_indicators(text):
    checks = {
        "Upfront payment": [
            r"registration fee", r"security deposit",
            r"pay.*fee", r"training fee", r"processing fee"
        ],
        "Unrealistic promises": [
            r"guaranteed job", r"earn money instantly",
            r"no experience.*high salary",
            r"easy money", r"instant income"
        ],
        "Unusual communication": [
            r"telegram", r"whatsapp only",
            r"contact.*personal gmail",
            r"contact.*yahoo"
        ],
        "Pressure tactics": [
            r"apply immediately", r"limited slots",
            r"urgent hiring", r"act now"
        ],
        "Sensitive information requests": [
            r"bank account details", r"credit card details",
            r"send.*otp", r"share.*password"
        ]
    }

    found = []

    for category, patterns in checks.items():
        matches = []
        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE):
                matches.append(pattern.replace(".*", " "))
        if matches:
            found.append((category, matches))

    return found


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## 🛡️ JOBSHIELD AI")
    st.caption("THREAT INTELLIGENCE PLATFORM")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "Scan History", "About the AI"]
    )

    st.divider()
    st.markdown("### SYSTEM STATUS")
    st.success("AI Model Loaded")
    st.caption("TF-IDF + Logistic Regression")
    st.caption("Version 1.0 | BuildFest 2026")

    st.divider()
    st.caption("YOUR CAREER. YOUR SECURITY.")


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">AI-POWERED THREAT DETECTION</div>
        <h1>Every opportunity deserves a closer look.</h1>
        <p>
        Analyze job and internship postings, identify suspicious
        indicators, and make safer career decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="info-card">
        <h3>INTELLIGENCE ENGINE</h3>
        <p>Machine Learning</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
        <h3>ANALYSIS METHOD</h3>
        <p>Text Classification</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-card">
        <h3>MISSION</h3>
        <p>Safer Job Search</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">🔍 Job Posting Analyzer</div>',
                unsafe_allow_html=True)

    st.markdown(
        '<p class="small-muted">Paste the complete job or internship '
        'description below to begin your security analysis.</p>',
        unsafe_allow_html=True
    )

    job_text = st.text_area(
        "Job description",
        height=230,
        placeholder="Paste the job title, company details, description, requirements and benefits...",
        label_visibility="collapsed"
    )

    analyze = st.button(
        "🛡️  ANALYZE JOB POSTING",
        use_container_width=True
    )

    if analyze:
        if len(job_text.strip()) < 30:
            st.warning("Please enter a more detailed job posting (at least 30 characters).")
        else:
            vector = tfidf.transform([job_text])
            prediction = model.predict(vector)[0]
            probabilities = model.predict_proba(vector)[0]
            risk_score = float(probabilities[1] * 100)

            indicators = find_indicators(job_text)

            result = {
                "prediction": int(prediction),
                "risk_score": risk_score,
                "indicators": indicators,
                "text": job_text,
                "time": datetime.now().strftime("%d %b %Y, %I:%M %p")
            }

            st.session_state.result = result
            st.session_state.history.insert(0, result)

    # ---------------- RESULTS ----------------

    result = st.session_state.result

    if result:
        st.markdown("---")
        st.markdown('<div class="section-title">📊 Security Analysis Report</div>',
                    unsafe_allow_html=True)

        risk = result["risk_score"]

        if result["prediction"] == 1:
            st.error("⚠️ Potentially Fraudulent Job Posting")
        else:
            st.success("✅ Likely Legitimate Job Posting")

        st.markdown("### Fraud Risk Score")
        st.progress(int(round(risk)))
        st.markdown(f"## {risk:.2f}%")
        st.caption(
            "Model-estimated fraud probability. This is not a verified "
            "fraud determination or a guarantee of safety."
        )

        left, right = st.columns(2)

        with left:
            st.markdown("### 🔎 Suspicious Indicators")

            if result["indicators"]:
                for category, matches in result["indicators"]:
                    st.warning(f"**{category}**")
                    st.caption("Matched text patterns: " + ", ".join(matches))
            else:
                st.info("No indicators from our current text-based checks were found.")

        with right:
            st.markdown("### 🧠 Model Assessment")
            st.write(
                "The trained machine-learning model analyzed the "
                "posting using its learned text patterns."
            )
            st.metric("Estimated fraud probability", f"{risk:.2f}%")
            st.metric(
                "Model classification",
                "Potentially fraudulent" if result["prediction"] == 1
                else "Likely legitimate"
            )

        st.markdown("### 🛡️ Recommended Safety Checks")

        checklist = [
            "Verify the company through its official website.",
            "Check whether the recruiter uses an official company email.",
            "Never pay registration, interview or security fees.",
            "Do not share OTPs, passwords or banking credentials.",
            "Confirm the job opening through an independent source."
        ]

        for item in checklist:
            st.markdown(f"- {item}")

        with st.expander("View analyzed job description"):
            st.write(result["text"])

        st.caption("Analysis time: " + result["time"])


# ---------------- HISTORY ----------------

elif page == "Scan History":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">ACTIVITY CENTER</div>
        <h1>Scan History</h1>
        <p>Review job postings analyzed during this session.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.history:
        for i, item in enumerate(st.session_state.history):
            status = (
                "⚠️ Potentially Fraudulent"
                if item["prediction"] == 1
                else "✅ Likely Legitimate"
            )

            with st.expander(
                f"{item['time']} | {status} | Risk: {item['risk_score']:.2f}%"
            ):
                st.write(item["text"])
    else:
        st.info("No scans yet. Analyze a job posting to create your first report.")

    if st.session_state.history:
        if st.button("Clear Session History"):
            st.session_state.history = []
            st.session_state.result = None
            st.rerun()


# ---------------- ABOUT ----------------

elif page == "About the AI":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">BEHIND THE TECHNOLOGY</div>
        <h1>Meet the intelligence behind JobShield.</h1>
        <p>Machine learning designed to help people identify potentially fraudulent job opportunities.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### ⚙️ How it works")

    st.markdown("""
    1. **Input:** A user submits a job or internship description.
    2. **Text processing:** TF-IDF converts the text into numerical features.
    3. **Classification:** Logistic Regression estimates the likelihood of fraud.
    4. **Indicators:** Additional text-based checks highlight selected warning signs.
    5. **Report:** The user receives a risk estimate and safety recommendations.
    """)

    st.markdown("### 🧪 Model Information")

    st.write("**Algorithm:** Logistic Regression")
    st.write("**Feature extraction:** TF-IDF")
    st.write("**Training data:** Real and fraudulent job posting dataset")
    st.write("**Test accuracy:** Approximately 98%")
    st.write("**Fraud recall:** Approximately 90%")

    st.warning(
        "These evaluation metrics describe performance on our test dataset. "
        "They do not guarantee the same performance on every real-world job posting."
    )

    st.markdown("### 🎯 Our Mission")

    st.write(
        "JobShield AI aims to help job seekers recognize warning signs "
        "in suspicious opportunities and make more informed decisions."
    )

# ---------------- FOOTER ----------------

st.markdown("---")
st.markdown(
    '<p style="text-align:center;color:#71859D;font-size:12px;">'
    'JOBSHIELD AI · AI BUILDFEST 2026 · YOUR CAREER. YOUR SECURITY.'
    '</p>',
    unsafe_allow_html=True
)
