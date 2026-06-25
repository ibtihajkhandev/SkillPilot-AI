import streamlit as st
import os
from dotenv import load_dotenv
from ui.styles import apply_styles
from agents.resume_agent import ResumeAgent
from agents.skill_agent import SkillAnalysisAgent
from agents.career_agent import CareerPlanningAgent
from agents.report_agent import FinalReportAgent
from security.guardrails import validate_file, sanitize_text, check_prompt_injection

# Load environment variables
load_dotenv()

# App configuration
st.set_page_config(
    page_title="SkillPilot — AI Career Navigator",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply premium styles
apply_styles()

# Sidebar Setup
st.sidebar.markdown("<h2 class='gradient-text'>✈️ SkillPilot</h2>", unsafe_allow_html=True)
st.sidebar.caption("Multi-Agent AI Career Navigator")
st.sidebar.divider()

# Verify API key is present in environment
api_key = os.getenv("GOOGLE_API_KEY")
if api_key:
    st.sidebar.success("API Key loaded successfully!")
else:
    st.sidebar.error("GOOGLE_API_KEY not found in env. Please set it in your .env file.")

# Main Page Layout
st.markdown("<h1 class='gradient-text'>✈️ SkillPilot: AI Career Navigator</h1>", unsafe_allow_html=True)
st.write("Navigate your professional journey. Upload your resume and define your destination to generate a step-by-step career transition roadmap.")

st.divider()

# Layout Columns
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("### 📋 Input Profile & Destination")
    
    with st.container(border=True):
        # Target Career Goal Input
        career_goal = st.text_input(
            "Target Career Goal / Job Title",
            placeholder="e.g., Senior Machine Learning Engineer, Technical Product Manager",
            help="The specific job title or role you want to transition to."
        )
        
        # Experience Input
        experience_years = st.number_input(
            "Years of Professional Experience",
            min_value=0,
            max_value=40,
            value=2,
            step=1
        )
        
        # Resume PDF Upload
        uploaded_file = st.file_uploader(
            "Upload Resume (PDF format only)",
            type=["pdf"],
            help="Please upload your resume in PDF format for multi-agent skill gap analysis."
        )
        
        # Action Button
        analyze_btn = st.button("🚀 Analyze & Generate Roadmap", use_container_width=True)

with col2:
    st.markdown("### 🗺️ Career Navigator Report")
    
    if analyze_btn:
        # 1. Input Sanitization
        sanitized_goal = sanitize_text(career_goal)
        
        # 2. Input Security Validations
        is_file_valid, file_error = validate_file(uploaded_file)
        has_injection, injection_error = check_prompt_injection(sanitized_goal)
        
        if not uploaded_file:
            st.warning("Please upload your PDF resume first.")
        elif not career_goal.strip():
            st.warning("Please enter your Target Career Goal.")
        elif not is_file_valid:
            st.error(file_error)
        elif has_injection:
            st.error(injection_error)
        else:
            with st.spinner("Orchestrating AI career navigation agents..."):
                try:
                    # 1. Resume Agent Analysis
                    resume_agent = ResumeAgent()
                    profile = resume_agent.analyze_resume(uploaded_file)
                    st.success("Resume parsed successfully!")
                    
                    # 2. Skill Agent Analysis
                    skills = profile.get("skills", [])
                    skill_agent = SkillAnalysisAgent()
                    gap_report = skill_agent.analyze_gaps(skills, sanitized_goal)
                    st.success("Skill gap analysis complete!")
                    
                    # 3. Career Agent Analysis
                    missing_skills = gap_report.get("missing_skills", [])
                    career_agent = CareerPlanningAgent()
                    roadmap = career_agent.generate_roadmap(missing_skills, sanitized_goal, experience_years)
                    st.success("Career transition roadmap generated!")
                    
                    # 4. Final Report Agent Synthesis
                    report_agent = FinalReportAgent()
                    summary_report = report_agent.generate_final_report(profile, gap_report, roadmap, sanitized_goal)
                    st.success("Executive synthesis complete!")
                    
                    # Display structured details nicely
                    st.subheader(f"👤 Candidate Profile: {profile.get('name', 'Unknown')}")
                    st.write(f"**Email:** {profile.get('email', 'N/A')}")
                    st.write(f"**Summary:** {profile.get('summary', '')}")
                    
                    st.divider()
                    
                    # Executive Summary Section
                    st.markdown("### 📊 Executive Synthesis")
                    st.write(summary_report.get("executive_summary", ""))
                    
                    st.markdown("#### ⚡ Immediate Action Steps")
                    for action in summary_report.get("immediate_actions", []):
                        st.write(f"✅ {action}")
                        
                    st.markdown("#### 📈 Long-Term Career Outlook")
                    st.write(summary_report.get("long_term_outlook", ""))
                    
                    st.divider()
                    
                    # Skill Gap visualization
                    st.subheader("📊 Skill Gap Analysis")
                    st.metric(label="Skill Compatibility Score", value=f"{gap_report.get('overlap_percentage', 0.0)}%")
                    st.write(f"**Overview:** {gap_report.get('explanation', '')}")
                    
                    col_match, col_miss = st.columns(2)
                    with col_match:
                        st.markdown("##### ✅ Matching Skills")
                        for s in gap_report.get("matching_skills", []):
                            st.write(f"- {s}")
                    with col_miss:
                        st.markdown("##### ❌ Missing / Required Skills")
                        for s in gap_report.get("missing_skills", []):
                            st.write(f"- {s}")
                            
                    st.divider()
                    
                    # Career Roadmap visualization
                    st.subheader(f"🗺️ Transition Roadmap (Time Estimate: {roadmap.get('time_estimate')})")
                    
                    st.markdown("#### 📚 Learning Milestones")
                    for step in roadmap.get("steps", []):
                        with st.expander(f"📍 {step.get('title')} ({step.get('duration')})"):
                            st.write(step.get("description"))
                            
                    st.markdown("#### 🛠️ Recommended Portfolio Projects")
                    for project in roadmap.get("projects", []):
                        with st.container(border=True):
                            st.markdown(f"**Project: {project.get('title')}**")
                            st.write(project.get("description"))
                            st.caption(f"**Demonstrates:** {', '.join(project.get('skills_demonstrated', []))}")
                            
                    st.divider()
                    
                    st.write("#### 💼 Experience History")
                    for exp in profile.get("experience", []):
                        st.markdown(f"- **{exp.get('role')}** at *{exp.get('company')}* ({exp.get('duration')})")
                        st.caption(exp.get("description"))
                        
                    st.write("#### 🎓 Education & Certifications")
                    for edu in profile.get("education", []):
                        st.markdown(f"- {edu}")
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
    else:
        st.info("Provide your resume and target goal on the left, then click 'Analyze & Generate Roadmap' to start the system.")
