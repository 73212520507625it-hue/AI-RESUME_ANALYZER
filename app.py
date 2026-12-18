
import streamlit as st
import re

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and analyze your skills.")

name = st.text_input("Enter Your Name")
job = st.selectbox(
    "Select Job Role",
    ["Python Developer", "Web Developer", "Data Analyst", "Java Developer"]
)

resume = st.file_uploader("Upload Resume", type=["txt"])

if st.button("Analyze Resume"):
    if name and resume:
        text = resume.read().decode("utf-8", errors="ignore")

        skills = [
            "Python", "Java", "HTML", "CSS",
            "JavaScript", "SQL", "Machine Learning",
            "React", "C++", "Data Science"
        ]

        found = [skill for skill in skills
                 if re.search(r"\b" + re.escape(skill) + r"\b",
                              text, re.IGNORECASE)]

        st.success("Resume Analyzed Successfully!")
        st.write("Candidate:", name)
        st.write("Selected Job:", job)
        st.write("Skills Found:", found)

        if found:
            st.write("Number of Skills:", len(found))
        else:
            st.warning("No matching skills found.")

    else:
        st.error("Enter your name and upload your resume.")
