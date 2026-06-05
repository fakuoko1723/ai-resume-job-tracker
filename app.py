import streamlit as st
import pandas as pd

from resume_parser import extract_text_from_pdf
from matcher import calculate_match_score, compare_skills
from database import create_table, add_application, get_applications

create_table()

st.title("AI Resume / Job Match Tracker")

st.write("Compare your resume to a job description and track your job applications.")

tab1, tab2 = st.tabs(["Resume Matcher", "Job Tracker Dashboard"])

with tab1:
    st.header("Resume Matcher")

    company_name = st.text_input("Company Name")

    job_title = st.text_input("Job Title")

    uploaded_resume = st.file_uploader("Upload your resume PDF", type=["pdf"])

    job_description = st.text_area(
        "Paste the job description here",
        height=250
    )

    if "last_match_score" not in st.session_state:
        st.session_state.last_match_score = None

    if "last_company_name" not in st.session_state:
        st.session_state.last_company_name = ""

    if "last_job_title" not in st.session_state:
        st.session_state.last_job_title = ""

    if st.button("Analyze Match"):
        if uploaded_resume is None:
            st.error("Please upload your resume first.")
        elif not job_description:
            st.error("Please paste a job description first.")
        else:
            resume_text = extract_text_from_pdf(uploaded_resume)

            match_score = calculate_match_score(resume_text, job_description)
            matched_skills, missing_skills = compare_skills(
                resume_text,
                job_description
            )

            st.session_state.last_match_score = match_score
            st.session_state.last_company_name = company_name
            st.session_state.last_job_title = job_title

            st.success("Analysis complete!")

            if company_name or job_title:
                st.subheader("Job Info")
                st.write(f"Company: {company_name}")
                st.write(f"Job Title: {job_title}")

            st.subheader("Match Score")
            st.metric("Resume Match", f"{match_score}%")

            st.subheader("Matched Skills")
            if matched_skills:
                for skill in matched_skills:
                    st.success(skill)
            else:
                st.warning("No matched skills found.")

            st.subheader("Missing Skills")
            if missing_skills:
                for skill in missing_skills:
                    st.error(skill)
            else:
                st.success("No missing skills found.")

            st.subheader("Resume Text Preview")
            st.write(resume_text[:1000])

            st.subheader("Job Description Preview")
            st.write(job_description[:1000])

    st.divider()

    st.subheader("Save This Job")

    status = st.selectbox(
        "Application Status",
        ["Interested", "Applied", "Interviewing", "Rejected", "Offer"]
    )

    if st.button("Save Job to Tracker"):
        if not st.session_state.last_company_name:
            st.error("Please enter a company name and analyze the match first.")
        elif not st.session_state.last_job_title:
            st.error("Please enter a job title and analyze the match first.")
        elif st.session_state.last_match_score is None:
            st.error("Please analyze the match before saving.")
        else:
            add_application(
                st.session_state.last_company_name,
                st.session_state.last_job_title,
                st.session_state.last_match_score,
                status
            )

            st.success("Job saved to tracker!")


with tab2:
    st.header("Job Tracker Dashboard")

    applications = get_applications()

    if applications:
        df = pd.DataFrame(
            applications,
            columns=[
                "Company",
                "Job Title",
                "Match Score",
                "Status",
                "Date Added"
            ]
        )

        total_jobs = len(df)
        average_score = round(df["Match Score"].mean(), 2)
        highest_score = df["Match Score"].max()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Jobs", total_jobs)

        with col2:
            st.metric("Average Match Score", f"{average_score}%")

        with col3:
            st.metric("Highest Match Score", f"{highest_score}%")

        st.subheader("Match Scores by Job")

        chart_data = df[["Company", "Job Title", "Match Score"]].copy()

        chart_data["Job"] = (
            chart_data["Company"] + " - " + chart_data["Job Title"]
        )

        st.bar_chart(
            chart_data,
            x="Job",
            y="Match Score"
        )

        st.subheader("Filter Applications")

        selected_status = st.selectbox(
            "View jobs by status",
            ["All", "Interested", "Applied", "Interviewing", "Rejected", "Offer"]
        )

        if selected_status != "All":
            filtered_df = df[df["Status"] == selected_status]
        else:
            filtered_df = df

        st.dataframe(filtered_df, use_container_width=True)

        csv = filtered_df.to_csv(index=False)

        st.download_button(
            label="Download Applications as CSV",
            data=csv,
            file_name="job_applications.csv",
            mime="text/csv"
        )

    else:
        st.info("No saved jobs yet.")