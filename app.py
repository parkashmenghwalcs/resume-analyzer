import streamlit as st
from analyzer import extract_text, load_skills, analyze_resume, generate_feedback

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("🚀 AI Resume Analyzer")

roles = load_skills()
selected_role = st.selectbox("Select Job Role", list(roles.keys()))

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    text = extract_text(uploaded_file)
    skills = roles[selected_role]

    score, found, missing = analyze_resume(text, skills)
    feedback = generate_feedback(score, missing)

    st.subheader("📊 Resume Score")
    st.progress(score)
    st.write(f"Score: {score}%")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("✅ Skills Found")
        st.write(found)

    with col2:
        st.subheader("❌ Missing Skills")
        st.write(missing)

    st.subheader("💡 Feedback")
    for f in feedback:
        st.write("- " + f)