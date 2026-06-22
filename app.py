import streamlit as st
import tempfile

from resume_loader import load_resume
from skill_extractor import extract_skills
from ats_score import calculate_ats_score
from job_matcher import find_missing_skills
from agent import get_resume_insights


st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide"
)


st.title("📄 AI Resume Analyzer + ATS Score")


uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)


if uploaded_file is not None:

    # Save uploaded PDF temporarily

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as tmp:

        tmp.write(uploaded_file.read())

        pdf_path = tmp.name


    st.success("✅ Resume Uploaded Successfully")


    # Load Resume

    docs = load_resume(pdf_path)


    st.write("**Total Pages:**", len(docs))


    # Combine all pages

    full_text = ""

    for doc in docs:

        full_text += doc.page_content


    # Resume Preview

    st.subheader("📄 Resume Preview")

    st.write(full_text[:1000])


    # Extract Skills

    skills = extract_skills(full_text)


    st.subheader("🛠 Extracted Skills")


    if len(skills) > 0:

        for skill in skills:

            st.write("✅", skill)

    else:

        st.write("No skills found")


    # Job Description

    st.subheader("💼 Enter Job Description")


    job_description = st.text_area(

        "Paste Job Description Here",

        height=200

    )


    if job_description:


        # ATS Score

        ats_score = calculate_ats_score(

            full_text,

            job_description

        )


        st.subheader("📊 ATS Score")


        st.metric(

            "Resume Match",

            f"{ats_score}%"

        )


        # Job Skills

        job_skills = extract_skills(

            job_description

        )


        # Missing Skills

        missing_skills = find_missing_skills(

            skills,

            job_skills

        )


        st.subheader("❌ Missing Skills")


        if len(missing_skills) > 0:

            for skill in missing_skills:

                st.write("❌", skill)

        else:

            st.success("No Missing Skills")


        # AI Recommendation

        insights = get_resume_insights(

            skills,

            ats_score,

            missing_skills

        )


        st.subheader("🤖 AI Recommendation")


        st.write(

            insights["Recommendation"]

        )