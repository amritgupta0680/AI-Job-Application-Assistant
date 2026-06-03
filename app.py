import streamlit as st
import urllib.parse
import os
import re

from tools.pdf_parser import extract_pdf_text
from agents.supervisor import graph
from tools.email_tool import send_email

# Page Setup
st.set_page_config(
    page_title="AI Job Application Assistant",
    page_icon="🚀",
    layout="wide"
)

# Custom Styling Injection
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap');

    /* Global Typography & Background Override */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        font-family: 'Inter', sans-serif !important;
        background: radial-gradient(circle at 50% 50%, rgba(26, 26, 32, 1) 0%, rgba(15, 15, 18, 1) 100%) !important;
        color: #f1f5f9 !important;
    }

    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700 !important;
        letter-spacing: -0.5px !important;
        color: #f8fafc !important;
    }

    /* Custom Premium Glassmorphic Cards */
    .custom-card {
        background: rgba(30, 30, 40, 0.6);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 28px;
        margin-bottom: 24px;
        box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.5);
        transition: all 0.3s ease;
    }
    .custom-card:hover {
        border-color: rgba(59, 130, 246, 0.4);
        box-shadow: 0 12px 40px 0 rgba(59, 130, 246, 0.15);
        transform: translateY(-2px);
    }

    /* Skills Badges Formatting */
    .skills-container {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        padding: 10px 0;
    }
    .badge-matched {
        background-color: rgba(46, 213, 115, 0.15);
        color: #2ed573;
        border: 1px solid rgba(46, 213, 115, 0.3);
        padding: 6px 14px;
        border-radius: 30px;
        font-size: 14px;
        font-weight: 600;
        display: inline-block;
        margin: 5px;
        box-shadow: 0 2px 8px rgba(46, 213, 115, 0.1);
        transition: all 0.2s ease;
    }
    .badge-matched:hover {
        background-color: rgba(46, 213, 115, 0.22);
        transform: translateY(-1px);
    }
    .badge-missing {
        background-color: rgba(255, 71, 87, 0.15);
        color: #ff4757;
        border: 1px solid rgba(255, 71, 87, 0.3);
        padding: 6px 14px;
        border-radius: 30px;
        font-size: 14px;
        font-weight: 600;
        display: inline-block;
        margin: 5px;
        box-shadow: 0 2px 8px rgba(255, 71, 87, 0.1);
        transition: all 0.2s ease;
    }
    .badge-missing:hover {
        background-color: rgba(255, 71, 87, 0.22);
        transform: translateY(-1px);
    }

    /* Styled Buttons Override */
    .stButton > button {
        font-family: 'Outfit', sans-serif !important;
        font-weight: 600 !important;
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%) !important;
        color: #ffffff !important;
        border: none !important;
        padding: 12px 24px !important;
        border-radius: 12px !important;
        width: 100% !important;
        box-shadow: 0 4px 14px rgba(59, 130, 246, 0.35) !important;
        transition: all 0.25s ease !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(59, 130, 246, 0.5) !important;
        background: linear-gradient(135deg, #4f46e5 0%, #2563eb 100%) !important;
    }

    /* Style for text inputs & areas to match glass theme */
    div[data-baseweb="input"], div[data-baseweb="textarea"] {
        background-color: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 10px !important;
        color: #f1f5f9 !important;
    }

    /* File Uploader Custom Styling for High Visibility */
    [data-testid="stFileUploader"] {
        background-color: rgba(255, 255, 255, 0.01) !important;
        border: 2px dashed rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        padding: 16px !important;
        transition: all 0.3s ease !important;
    }
    [data-testid="stFileUploader"]:hover {
        border-color: #3b82f6 !important;
        background-color: rgba(59, 130, 246, 0.03) !important;
    }
    [data-testid="stFileUploader"] button {
        background: rgba(255, 255, 255, 0.08) !important;
        color: #ffffff !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        border-radius: 8px !important;
        padding: 6px 16px !important;
        font-weight: 500 !important;
        box-shadow: none !important;
        width: auto !important;
    }
    [data-testid="stFileUploader"] button:hover {
        background: #3b82f6 !important;
        border-color: #3b82f6 !important;
        color: #ffffff !important;
        transform: none !important;
        box-shadow: none !important;
    }
    /* Fix file uploader text colors */
    [data-testid="stFileUploader"] section [data-testid="stMarkdownContainer"] p {
        color: #94a3b8 !important;
    }
    [data-testid="stFileUploader"] small {
        color: #64748b !important;
    }
</style>
""", unsafe_allow_html=True)

# Helper function to render badges
def render_skills_badges(skills, is_matched=True):
    if not skills:
        return '<p style="color: #a4b0be; font-style: italic;">No skills detected in this category.</p>'
    
    badge_class = "badge-matched" if is_matched else "badge-missing"
    badge_html = ""
    for skill in skills:
        badge_html += f'<span class="{badge_class}">{skill}</span>'
    return f'<div class="skills-container">{badge_html}</div>'

# Helper function to render a gorgeous Match Score Gauge
def render_match_score(score):
    if score >= 80:
        color = "#2ed573"  # Emerald
        status_text = "Highly Compatible"
    elif score >= 50:
        color = "#ffa502"  # Vibrant Orange
        status_text = "Moderately Compatible"
    else:
        color = "#ff4757"  # Coral Red
        status_text = "Requires Skill Alignment"
        
    html = f"""
    <div style="
        background: linear-gradient(135deg, rgba(30, 30, 45, 0.8) 0%, rgba(20, 20, 25, 0.8) 100%);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 30px;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    ">
        <h3 style="margin: 0; color: #94a3b8; font-size: 15px; font-weight: 600; text-transform: uppercase; letter-spacing: 1.5px;">ATS Match Score Analysis</h3>
        <div style="font-size: 72px; font-weight: 800; color: {color}; margin: 5px 0; font-family: 'Outfit', sans-serif;">{score}%</div>
        <div style="color: {color}; font-weight: 600; font-size: 16px; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 15px;">{status_text}</div>
        <div style="
            height: 10px;
            width: 100%;
            background-color: rgba(255, 255, 255, 0.08);
            border-radius: 5px;
            overflow: hidden;
            margin: 10px auto 0;
            max-width: 450px;
        ">
            <div style="
                height: 100%;
                width: {score}%;
                background-color: {color};
                border-radius: 5px;
                box-shadow: 0 0 15px {color};
            "></div>
        </div>
    </div>
    """
    return html

# App Header
st.markdown("""
<div style="text-align: center; padding: 15px 0 35px 0;">
    <h1 style="font-size: 44px; font-weight: 800; background: linear-gradient(135deg, #60a5fa 0%, #3b82f6 50%, #1d4ed8 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 10px; font-family: 'Outfit', sans-serif;">
        🚀 AI Job Application Assistant
    </h1>
    <p style="font-size: 16px; color: #94a3b8; max-width: 650px; margin: 0 auto; line-height: 1.6;">
        Tailor your profile, analyze ATS compatibility metrics, and generate beautifully polished recruiter outreach emails instantly using cooperative AI agents.
    </p>
</div>
""", unsafe_allow_html=True)

# Session State Initialization
if "generated_email" not in st.session_state:
    st.session_state.generated_email = ""

if "change_notes" not in st.session_state:
    st.session_state.change_notes = ""

if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

if "match_score" not in st.session_state:
    st.session_state.match_score = 0

if "matched_skills" not in st.session_state:
    st.session_state.matched_skills = []

if "missing_skills" not in st.session_state:
    st.session_state.missing_skills = []

# Main Input Section - Side by Side Grid
col_left, col_right = st.columns(2, gap="large")

with col_left:
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("📄 Resume Upload")
    resume = st.file_uploader(
        "Upload Resume",
        type=["pdf"],
        label_visibility="collapsed"
    )
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("📧 Recruiter Contact")
    recruiter_email = st.text_input(
        "Recruiter Email",
        placeholder="recruiter@targetcompany.com"
    )
    email_subject = st.text_input(
        "Email Subject",
        value="Application for AI Engineer Position",
        placeholder="Application for..."
    )
    st.markdown('</div>', unsafe_allow_html=True)

with col_right:
    st.markdown('<div class="custom-card" style="height: 100%;">', unsafe_allow_html=True)
    st.subheader("🎯 Job Description")
    job_description = st.text_area(
        "Paste Job Description",
        placeholder="Paste full job posting requirements and description here...",
        height=322,
        label_visibility="collapsed"
    )
    st.markdown('</div>', unsafe_allow_html=True)

# Central Call to Action Button
st.markdown('<div style="margin-top: 15px; margin-bottom: 30px;">', unsafe_allow_html=True)
if st.button("🔍 Analyze Application & Tailor Email", use_container_width=True):
    if resume is None:
        st.error("Please upload a resume first.")
    elif job_description.strip() == "":
        st.error("Please paste the job description to match against.")
    else:
        # Create uploads folder if missing
        if not os.path.exists("uploads"):
            os.makedirs("uploads")
            
        path = f"uploads/{resume.name}"
        with open(path, "wb") as f:
            f.write(resume.read())

        with st.spinner("🧠 AI Agents parsing resume and analyzing semantic skill alignments..."):
            resume_text = extract_pdf_text(path)
            
            result = graph.invoke({
                "resume_text": resume_text,
                "job_description": job_description,
                "recruiter_email": recruiter_email,
                "email_subject": email_subject,
                "resume_skills": [],
                "jd_skills": [],
                "matched_skills": [],
                "missing_skills": [],
                "match_score": 0,
                "generated_email": ""
            })

            # Extract content from <email_body> and <change_notes> tags
            raw_email = result["generated_email"]
            email_body_match = re.search(r'<email_body>(.*?)</email_body>', raw_email, re.DOTALL)
            change_notes_match = re.search(r'<change_notes>(.*?)</change_notes>', raw_email, re.DOTALL)
            
            if email_body_match:
                email_body = email_body_match.group(1).strip()
            else:
                email_body = raw_email.strip()
                
            if change_notes_match:
                change_notes = change_notes_match.group(1).strip()
            else:
                change_notes = ""

            # Save results strictly to session state for persistence
            st.session_state.match_score = result["match_score"]
            st.session_state.matched_skills = result["matched_skills"]
            st.session_state.missing_skills = result["missing_skills"]
            st.session_state.generated_email = email_body
            st.session_state.change_notes = change_notes
            st.session_state.analysis_done = True
st.markdown('</div>', unsafe_allow_html=True)

# Persistent Analysis Display
if st.session_state.analysis_done:
    # 1. Gorgeous Visual Gauge
    st.markdown(render_match_score(st.session_state.match_score), unsafe_allow_html=True)

    # 2. Side-by-Side Skills Badges Layout
    col_skills1, col_skills2 = st.columns(2, gap="medium")

    with col_skills1:
        st.markdown(f"""
        <div class="custom-card" style="height: 100%;">
            <h3 style="color: #2ed573; margin-top: 0; display: flex; align-items: center; gap: 8px;">
                ✅ Matched Skills ({len(st.session_state.matched_skills)})
            </h3>
            <p style="color: #94a3b8; font-size: 14px; margin-bottom: 15px;">
                Identified matching capabilities in your resume:
            </p>
            {render_skills_badges(st.session_state.matched_skills, is_matched=True)}
        </div>
        """, unsafe_allow_html=True)

    with col_skills2:
        st.markdown(f"""
        <div class="custom-card" style="height: 100%;">
            <h3 style="color: #ff4757; margin-top: 0; display: flex; align-items: center; gap: 8px;">
                ❌ Missing Skills ({len(st.session_state.missing_skills)})
            </h3>
            <p style="color: #94a3b8; font-size: 14px; margin-bottom: 15px;">
                Target job skills not semantically detected in your resume:
            </p>
            {render_skills_badges(st.session_state.missing_skills, is_matched=False)}
        </div>
        """, unsafe_allow_html=True)

    # Space separator
    st.markdown('<div style="margin-top: 25px;"></div>', unsafe_allow_html=True)

    # 3. Email Preview and Actions
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.subheader("📧 Tailored Outreach Email")
    st.markdown('<p style="color: #94a3b8; font-size: 14px; margin-top: -10px; margin-bottom: 15px;">Review or edit the polished text below before sending to the recruiter.</p>', unsafe_allow_html=True)
    
    st.session_state.generated_email = st.text_area(
        "Edit Email Before Sending",
        value=st.session_state.generated_email,
        height=320,
        label_visibility="collapsed"
    )

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        if st.button("✉️ Send Directly (via SMTP)", use_container_width=True):
            if recruiter_email.strip() == "":
                st.error("Please enter a Recruiter Email in the inputs section.")
            else:
                with st.spinner("Sending outreach email through secure SMTP..."):
                    success = send_email(
                        recruiter_email,
                        email_subject,
                        st.session_state.generated_email
                    )
                if success:
                    st.success("✅ Outreach Email Sent Successfully!")
                else:
                    st.error("❌ Failed to send email. Check SMTP credentials in `.env` file.")

    with col2:
        encoded_subject = urllib.parse.quote(email_subject)
        encoded_body = urllib.parse.quote(st.session_state.generated_email)
        mailto_url = f"mailto:{recruiter_email}?subject={encoded_subject}&body={encoded_body}"

        st.link_button(
            "💻 Open in Your Email App",
            mailto_url,
            use_container_width=True
        )
        
    if st.session_state.change_notes:
        formatted_notes = st.session_state.change_notes.replace('- ', '• ').replace('* ', '• ').replace('\n', '<br>')
        st.markdown('<div style="margin-top: 25px;"></div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div style="
            background: rgba(59, 130, 246, 0.05);
            border-left: 4px solid #3b82f6;
            border-radius: 8px;
            padding: 20px;
        ">
            <h4 style="color: #3b82f6; margin-top: 0; margin-bottom: 10px; display: flex; align-items: center; gap: 8px; font-family: 'Outfit', sans-serif;">
                💡 AI Refinement Insights
            </h4>
            <div style="color: #cbd5e1; font-size: 14px; line-height: 1.6; font-family: 'Inter', sans-serif;">
                {formatted_notes}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown('</div>', unsafe_allow_html=True)