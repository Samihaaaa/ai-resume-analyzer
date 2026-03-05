import streamlit as st
import fitz
from analyse_pdf import calculate_skill_match, get_ai_feedback

# Page Config
st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

# ---- CUSTOM UI STYLING ----
st.markdown("""
<style>

/* Main app background */
.stApp {
    background-color: #0F172A;
}

/* General text color */
html, body, [class*="css"]  {
    color: #F8FAFC;
}

/* Title styling */
h1 {
    color: #A084E8;
    text-align: center;
}

/* Buttons */
.stButton>button {
    background-color: #A084E8;
    color: green;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-weight: bold;
    border: none;
}

.stButton>button:hover {
    background-color: #8B6FD6;
    color: white;
}

/* Progress bar */
.stProgress > div > div > div > div {
    background-color: #A084E8;
}

/* Text area & input */
textarea, input {
    background-color: #1E293B !important;
    color: white !important;
    border-radius: 8px !important;
}

/* File uploader */
section[data-testid="stFileUploader"] {
    background-color: #1E293B;
    padding: 15px;
    border-radius: 12px;
}

/* Subheaders */
h2, h3 {
    color: #C4B5FD;
}

</style>
""", unsafe_allow_html=True)

# ---- APP UI ----
st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and compare it with a job description.")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description Here")

if uploaded_file and job_description:

    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    resume_text = ""

    for page in doc:
        resume_text += page.get_text()

    doc.close()

    score, matched, missing = calculate_skill_match(resume_text)

    st.subheader("📊 Match Score")

    if score >= 75:
        st.success(f"{score}% - Strong Match")
    elif score >= 50:
        st.warning(f"{score}% - Moderate Match")
    else:
        st.error(f"{score}% - Weak Match")

    st.progress(score)

    st.subheader("✅ Matched Skills")
    if matched:
        for skill in matched:
            st.write(f"- {skill}")
    else:
        st.write("No matched skills found.")

    st.subheader("❌ Missing Skills")
    if missing:
        for skill in missing:
            st.write(f"- {skill}")
    else:
        st.write("No missing skills.")

    st.subheader("🤖 AI Suggestions")
    feedback = get_ai_feedback(resume_text, job_description)
    st.write(feedback)

else:
    st.info("Upload resume and paste job description to analyze.")
    