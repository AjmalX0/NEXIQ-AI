# nexiq_ai.py
"""
NexIQ AI - Smart Learning Platform
Modern, professional UI with orange/white theme
"""

import streamlit as st
import google.generativeai as genai
from pdf_processor import extract_text_from_pdf, get_pdf_metadata
from mindmap_generator_v2 import generate_mindmap_data, create_mindmap_visualization_v2
from text_to_speech import create_audio_player
from PIL import Image
import io
import json
from datetime import datetime

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="NexIQ AI - Smart Learning",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Force sidebar state to expanded
st.markdown(
    """
    <script>
    // This ensures the sidebar stays expanded
    document.addEventListener('DOMContentLoaded', function() {
        const sidebar = window.parent.document.querySelector('[data-testid="stSidebar"]');
        if (sidebar) {
            sidebar.setAttribute('aria-expanded', 'true');
            sidebar.style.visibility = 'visible';
            sidebar.style.transform = 'none';
        }
    });
    </script>
    """,
    unsafe_allow_html=True
)

# --- NEXIQ AI MODERN CSS ---
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
        
        * {
            font-family: 'Inter', sans-serif;
        }
        
        /* Main app container */
        .main {
            background: white;
            min-height: 100vh;
            padding: 0;
            margin: 0;
        }
        
        /* Force sidebar to always be visible and not collapsible */
        [data-testid="stSidebar"] {
            background: hsl(0 0% 98%) !important;
            border-right: 1px solid hsl(220 13% 91%) !important;
            min-width: 300px !important;
            max-width: 300px !important;
            transform: none !important;
            transition: none !important;
            position: relative !important;
            z-index: 1 !important;
            height: 100vh !important;
            overflow-y: auto !important;
        }
        
        /* Hide the collapse button */
        [data-testid="collapsedControl"] {
            display: none !important;
        }
        
        /* Ensure main content doesn't overlap with sidebar */
        .main .block-container {
            max-width: calc(100% - 300px) !important;
            margin-left: 300px !important;
            padding: 2rem !important;
        }
        
        /* Fix for mobile view */
        @media (max-width: 768px) {
            [data-testid="stSidebar"] {
                min-width: 250px !important;
                max-width: 250px !important;
            }
            .main .block-container {
                max-width: calc(100% - 250px) !important;
                margin-left: 250px !important;
            }
        }
        
        /* Logo section */
        .logo-section {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 16px 16px 8px 16px;
        }
        margin-bottom: 24px;
        
        .logo-icon {
            width: 40px;
            height: 40px;
            background: linear-gradient(135deg, hsl(25 95% 53%), hsl(35 95% 58%));
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
            box-shadow: 0 4px 12px rgba(255, 107, 53, 0.3);
        }
        
        .logo-text h2 {
            margin: 0;
            font-size: 20px;
            font-weight: 700;
            color: hsl(240 5.9% 10%);
        }
        
        .logo-text p {
            margin: 0;
            font-size: 12px;
            color: hsl(0 0% 45.1%);
        }
        
        /* Navigation buttons */
        .nav-item {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 12px 16px;
            margin: 4px 0;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.2s;
            color: hsl(240 5.3% 26.1%);
            font-weight: 500;
            font-size: 14px;
        }
        
        .nav-item:hover {
            background: hsl(240 4.8% 95.9%);
        }
        
        .nav-item.active {
            background: linear-gradient(135deg, hsl(25 95% 53%), hsl(35 95% 58%));
            color: white;
            box-shadow: 0 4px 12px rgba(255, 107, 53, 0.3);
        }
        
        .nav-badge {
            margin-left: auto;
            padding: 2px 8px;
            background: hsl(142 76% 36%);
            color: white;
            border-radius: 12px;
            font-size: 11px;
            font-weight: 600;
        }
        
        /* Welcome header */
        .welcome-header {
            background: white;
            padding: 32px;
            border-radius: 16px;
            margin-bottom: 24px;
            border: 1px solid hsl(0 0% 89.8%);
        }
        
        .welcome-title {
            font-size: 32px;
            font-weight: 700;
            color: hsl(240 5.9% 10%);
            margin: 0 0 8px 0;
        }
        
        .welcome-title .highlight {
            color: hsl(25 95% 53%);
        }
        
        .welcome-subtitle {
            color: hsl(0 0% 45.1%);
            font-size: 16px;
            margin: 0;
        }
        
        .points-badge {
            float: right;
            font-size: 36px;
            font-weight: 800;
            color: hsl(25 95% 53%);
        }
        
        .points-label {
            float: right;
            clear: right;
            color: hsl(0 0% 45.1%);
            font-size: 14px;
            margin-top: 4px;
        }
        
        /* Stat cards */
        .stat-card {
            background: white;
            border: 1px solid hsl(0 0% 89.8%);
            border-radius: 16px;
            padding: 24px;
            transition: all 0.3s;
            height: 100%;
        }
        
        .stat-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 10px 40px -10px rgba(0,0,0,0.1);
        }
        
        .stat-icon {
            width: 48px;
            height: 48px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
            margin-bottom: 16px;
        }
        
        .stat-icon.orange {
            background: linear-gradient(135deg, hsl(25 95% 53%), hsl(35 95% 58%));
        }
        
        .stat-icon.green {
            background: linear-gradient(135deg, hsl(142 76% 36%), hsl(160 80% 40%));
        }
        
        .stat-icon.yellow {
            background: linear-gradient(135deg, hsl(47 96% 53%), hsl(55 96% 60%));
        }
        
        .stat-icon.purple {
            background: linear-gradient(135deg, hsl(258 90% 66%), hsl(280 90% 70%));
        }
        
        .stat-number {
            font-size: 32px;
            font-weight: 700;
            color: hsl(240 5.9% 10%);
            margin: 8px 0;
        }
        
        .stat-label {
            color: hsl(0 0% 45.1%);
            font-size: 14px;
            font-weight: 500;
        }
        
        .stat-badge {
            display: inline-block;
            padding: 4px 12px;
            background: hsl(25 95% 53%);
            color: white;
            border-radius: 12px;
            font-size: 12px;
            font-weight: 600;
            margin-top: 8px;
        }
        
        /* Material cards */
        .material-card {
            background: white;
            border: 1px solid hsl(0 0% 89.8%);
            border-radius: 16px;
            padding: 20px;
            margin: 12px 0;
            display: flex;
            align-items: center;
            gap: 16px;
            transition: all 0.3s;
        }
        
        .material-card:hover {
            border-color: hsl(25 95% 53%);
            box-shadow: 0 4px 20px rgba(255, 107, 53, 0.15);
        }
        
        .material-icon {
            width: 56px;
            height: 56px;
            background: linear-gradient(135deg, hsl(25 95% 53%), hsl(35 95% 58%));
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 28px;
            flex-shrink: 0;
        }
        
        .material-info {
            flex: 1;
        }
        
        .material-title {
            font-size: 16px;
            font-weight: 600;
            color: hsl(240 5.9% 10%);
            margin: 0 0 4px 0;
        }
        
        .material-meta {
            font-size: 13px;
            color: hsl(0 0% 45.1%);
            margin: 0;
        }
        
        .status-badge {
            padding: 6px 16px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
        }
        
        .status-ready {
            background: hsl(25 95% 95%);
            color: hsl(25 95% 53%);
        }
        
        .status-processing {
            background: hsl(47 96% 95%);
            color: hsl(47 96% 40%);
        }
        
        /* Buttons */
        .stButton>button {
            background: linear-gradient(135deg, #ff6b35, #ff8c5a);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 10px 24px;
            font-weight: 600;
            transition: all 0.3s;
            box-shadow: 0 4px 12px rgba(255, 107, 53, 0.3);
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(255, 107, 53, 0.4);
        }
        
        /* Upload section */
        .upload-box {
            background: white;
            border: 2px dashed hsl(0 0% 89.8%);
            border-radius: 16px;
            padding: 48px;
            text-align: center;
            transition: all 0.3s;
        }
        
        .upload-box:hover {
            border-color: hsl(25 95% 53%);
            background: hsl(25 95% 98%);
        }
        
        /* Quiz container */
        .quiz-question {
            background: white;
            border: 1px solid hsl(0 0% 89.8%);
            border-radius: 12px;
            padding: 24px;
            margin: 16px 0;
        }
        
        .quiz-question.correct {
            border-left: 4px solid hsl(142 76% 36%);
            background: hsl(142 76% 98%);
        }
        
        .quiz-question.incorrect {
            border-left: 4px solid hsl(0 84.2% 60.2%);
            background: hsl(0 84.2% 98%);
        }
        
        /* Progress bar */
        .progress-container {
            background: hsl(0 0% 96.1%);
            border-radius: 8px;
            height: 8px;
            overflow: hidden;
            margin: 12px 0;
        }
        
        .progress-fill {
            background: linear-gradient(90deg, hsl(25 95% 53%), hsl(35 95% 58%));
            height: 100%;
            border-radius: 8px;
            transition: width 0.3s;
        }
        
        /* Topics to improve */
        .topic-item {
            margin: 12px 0;
        }
        
        .topic-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 8px;
        }
        
        .topic-name {
            font-size: 14px;
            font-weight: 500;
            color: hsl(240 5.9% 10%);
        }
        
        .topic-percent {
            font-size: 14px;
            font-weight: 600;
            color: hsl(25 95% 53%);
        }
        
        .topic-meta {
            font-size: 12px;
            color: hsl(0 0% 45.1%);
            margin-top: 4px;
        }
        
        /* Chat message */
        .chat-message {
            background: white;
            border: 1px solid hsl(0 0% 89.8%);
            border-radius: 16px;
            padding: 20px;
            margin: 16px 0;
        }
        
        .chat-message.ai {
            border-left: 4px solid hsl(25 95% 53%);
        }
        
        .chat-avatar {
            width: 40px;
            height: 40px;
            background: linear-gradient(135deg, hsl(25 95% 53%), hsl(35 95% 58%));
            border-radius: 50%;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            margin-right: 12px;
            vertical-align: middle;
        }
        
        /* Input fields */
        .stTextInput>div>div>input,
        .stTextArea>div>div>textarea {
            border-radius: 8px;
            border: 1px solid hsl(0 0% 89.8%);
            padding: 12px;
        }
        
        .stTextInput>div>div>input:focus,
        .stTextArea>div>div>textarea:focus {
            border-color: hsl(25 95% 53%);
            box-shadow: 0 0 0 3px rgba(255, 107, 53, 0.1);
        }
        
        /* Radio buttons - remove default selection */
        .stRadio > div {
            gap: 12px;
        }
        
        .stRadio > div > label {
            background: white;
            border: 1px solid hsl(0 0% 89.8%);
            border-radius: 8px;
            padding: 12px 16px;
            cursor: pointer;
            transition: all 0.2s;
        }
        
        .stRadio > div > label:hover {
            border-color: hsl(25 95% 53%);
            background: hsl(25 95% 98%);
        }
        
        /* Section headers */
        .section-header {
            font-size: 20px;
            font-weight: 700;
            color: hsl(240 5.9% 10%);
            margin: 32px 0 16px 0;
            padding-bottom: 12px;
            border-bottom: 2px solid hsl(0 0% 89.8%);
        }
        
        /* View all link */
        .view-all {
            color: hsl(25 95% 53%);
            font-weight: 600;
            font-size: 14px;
            cursor: pointer;
            float: right;
        }
        
        .view-all:hover {
            text-decoration: underline;
        }
    </style>
""", unsafe_allow_html=True)

# --- SESSION STATE ---
if 'page' not in st.session_state:
    st.session_state.page = 'dashboard'
if 'pdf_uploaded' not in st.session_state:
    st.session_state.pdf_uploaded = False
if 'pdf_content' not in st.session_state:
    st.session_state.pdf_content = None
if 'pdf_metadata' not in st.session_state:
    st.session_state.pdf_metadata = None
if 'pdf_name' not in st.session_state:
    st.session_state.pdf_name = None
if 'materials_count' not in st.session_state:
    st.session_state.materials_count = 0
if 'quizzes_completed' not in st.session_state:
    st.session_state.quizzes_completed = 0
if 'total_points' not in st.session_state:
    st.session_state.total_points = 2450
if 'quiz_answers' not in st.session_state:
    st.session_state.quiz_answers = {}
if 'quiz_submitted' not in st.session_state:
    st.session_state.quiz_submitted = False
if 'flashcards' not in st.session_state:
    st.session_state.flashcards = []
if 'current_flashcard' not in st.session_state:
    st.session_state.current_flashcard = 0
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'uploaded_materials' not in st.session_state:
    st.session_state.uploaded_materials = []

DIFFICULTY_LEVELS = {
    "Beginner": "Assume the user is a beginner. Use simple language and basic concepts.",
    "Intermediate": "Assume the user has basic knowledge. Use moderate complexity.",
    "Advanced": "Assume the user is experienced. Include complex concepts and details.",
    "Expert": "Assume the user is an expert. Provide deep, nuanced analysis."
}

# --- SIDEBAR ---
def show_sidebar():
    with st.sidebar:
        # Logo
        st.markdown("""
            <div class="logo-section">
                <div class="logo-icon">🎓</div>
                <div class="logo-text">
                    <h2>NexIQ AI</h2>
                    <p>Smart Learning</p>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<p style='color: hsl(0 0% 45.1%); font-size: 12px; font-weight: 600; text-transform: uppercase; margin: 24px 0 12px 16px;'>Learning Hub</p>", unsafe_allow_html=True)
        
        # Navigation
        pages = [
            ("🏠", "Dashboard", "dashboard", None),
            ("📄", "Summary", "summary", None),
            ("❓", "Quiz Center", "quiz", "New"),
            ("⚡", "Flashcards", "flashcards", "AI"),
            ("🧠", "Mind Maps", "mindmap", None),
            ("💬", "AI Chat", "chat", None),
            ("📸", "Photo Solver", "photo_solver", None),
        ]
        
        for icon, label, page_id, badge in pages:
            active = "active" if st.session_state.page == page_id else ""
            badge_html = f'<span class="nav-badge">{badge}</span>' if badge else ''
            
            if st.button(f"{icon}  {label}", key=f"nav_{page_id}", use_container_width=True):
                st.session_state.page = page_id
                st.rerun()
        
        st.markdown("<hr style='border-color: hsl(220 13% 91%); margin: 24px 0;'>", unsafe_allow_html=True)
        
        # API Key
        st.markdown("<p style='color: hsl(0 0% 45.1%); font-size: 12px; font-weight: 600; text-transform: uppercase; margin: 16px 0 8px 16px;'>Account</p>", unsafe_allow_html=True)
        
        api_key = st.text_input(
            "🔑 API Key",
            type="password",
            help="Google AI Studio API Key",
            key="api_key",
            label_visibility="collapsed",
            placeholder="Enter your API key"
        )
        
        if api_key:
            st.success("✅ API Key Active", icon="✅")
        
        # Document info
        if st.session_state.pdf_uploaded and st.session_state.pdf_metadata:
            st.markdown("<p style='color: hsl(0 0% 45.1%); font-size: 12px; font-weight: 600; text-transform: uppercase; margin: 24px 0 8px 16px;'>Current Document</p>", unsafe_allow_html=True)
            st.info(f"📄 **{st.session_state.pdf_name}**\n\n{st.session_state.pdf_metadata['pages']} pages")
            
            if st.button("🔄 New Document", use_container_width=True):
                st.session_state.pdf_uploaded = False
                st.session_state.page = 'dashboard'
                st.rerun()

# --- PAGE FUNCTIONS ---

def show_dashboard():
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"""
            <div class="welcome-header">
                <h1 class="welcome-title">Welcome back, <span class="highlight">User!</span></h1>
                <p class="welcome-subtitle">Ready to continue your learning journey? You're on a 7-day streak! 🔥</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="welcome-header" style="text-align: center;">
                <div class="points-badge">{st.session_state.total_points}</div>
                <div class="points-label">Total Points</div>
            </div>
        """, unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon orange">📚</div>
                <div class="stat-number">{st.session_state.materials_count}</div>
                <div class="stat-label">Materials Uploaded</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon orange">🎯</div>
                <div class="stat-number">{st.session_state.quizzes_completed}</div>
                <div class="stat-label">Quizzes Completed</div>
                <span class="stat-badge">+5 today</span>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        avg_score = 85 if st.session_state.quizzes_completed > 0 else 0
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon green">📈</div>
                <div class="stat-number">{avg_score}%</div>
                <div class="stat-label">Average Score</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon yellow">🏆</div>
                <div class="stat-number">#{3 if st.session_state.quizzes_completed > 0 else '-'}</div>
                <div class="stat-label">Global Rank</div>
                <span class="stat-badge">Top 5%</span>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if not st.session_state.pdf_uploaded:
        st.markdown('<h2 class="section-header">📤 Upload Learning Material</h2>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("""
                <div class="upload-box">
                    <h2>📄 Upload Your PDF</h2>
                    <p style="color: hsl(0 0% 45.1%); margin: 16px 0;">
                        Upload any PDF document to start your learning journey
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            uploaded_file = st.file_uploader("Choose a PDF file", type=['pdf'], label_visibility="collapsed")
            
            if uploaded_file is not None:
                pdf_name = st.text_input("📝 Name this material (optional)", value=uploaded_file.name.replace('.pdf', ''))
                
                if st.button("✨ Process PDF", type="primary", use_container_width=True):
                    if not st.session_state.get('api_key'):
                        st.error("🛑 Please enter your API Key in the sidebar!")
                    else:
                        with st.spinner("Processing your PDF..."):
                            pdf_content = extract_text_from_pdf(uploaded_file)
                            
                            if pdf_content:
                                uploaded_file.seek(0)
                                pdf_metadata = get_pdf_metadata(uploaded_file)
                                
                                st.session_state.pdf_content = pdf_content
                                st.session_state.pdf_metadata = pdf_metadata
                                st.session_state.pdf_name = pdf_name
                                st.session_state.pdf_uploaded = True
                                st.session_state.materials_count += 1
                                
                                genai.configure(api_key=st.session_state.api_key)
                                model = genai.GenerativeModel('gemini-2.0-flash-exp')
                                st.session_state.chat_session = model.start_chat()
                                
                                st.success("✅ PDF processed successfully!")
                                st.rerun()
        
        with col2:
            st.markdown("""
                <div style="background: white; border: 1px solid hsl(0 0% 89.8%); border-radius: 16px; padding: 24px;">
                    <h3 style="margin-top: 0;">💡 Quick Tips</h3>
                    <ul style="color: hsl(0 0% 45.1%); line-height: 1.8;">
                        <li>Use text-based PDFs</li>
                        <li>Name your materials</li>
                        <li>Smaller files process faster</li>
                        <li>Try all features</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)
    
    if st.session_state.pdf_uploaded:
        st.markdown('<h2 class="section-header">📚 Current Material</h2>', unsafe_allow_html=True)
        
        st.markdown(f"""
            <div class="material-card">
                <div class="material-icon">📄</div>
                <div class="material-info">
                    <h4 class="material-title">{st.session_state.pdf_name}</h4>
                    <p class="material-meta">
                        ⏱️ Just now • 📄 {st.session_state.pdf_metadata['pages']} pages
                    </p>
                </div>
                <span class="status-badge status-ready">Ready</span>
            </div>
        """, unsafe_allow_html=True)

def show_summary_page():
    st.markdown('<h1 class="section-header">📄 AI Summary Generator</h1>', unsafe_allow_html=True)
    
    if not st.session_state.pdf_uploaded:
        st.warning("📤 Please upload a PDF first from the Dashboard!")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("### ⚙️ Summary Settings")
        summary_type = st.selectbox("Summary Type:", ["Detailed Summary", "Brief Overview", "Key Points"])
        difficulty = st.select_slider("Difficulty Level:", options=list(DIFFICULTY_LEVELS.keys()), value="Intermediate")
        
        generate_btn = st.button("✨ Generate Summary", type="primary", use_container_width=True)
    
    with col1:
        if generate_btn:
            with st.spinner(f"Creating {summary_type.lower()}..."):
                try:
                    genai.configure(api_key=st.session_state.api_key)
                    model = genai.GenerativeModel('gemini-2.0-flash-exp')
                    
                    if summary_type == "Key Points":
                        prompt = f"Extract 10-15 key points as a numbered list:\n\n{st.session_state.pdf_content[:15000]}"
                    elif summary_type == "Brief Overview":
                        prompt = f"Create a brief 300-500 word overview:\n\n{st.session_state.pdf_content[:15000]}"
                    else:
                        prompt = f"Create a comprehensive detailed summary:\n\n{st.session_state.pdf_content[:15000]}"
                    
                    response = model.generate_content(prompt)
                    st.session_state.summary_response = response.text
                    
                except Exception as e:
                    st.error(f"Error generating summary: {e}")
        
        if 'summary_response' in st.session_state:
            st.markdown(f"### {summary_type}")
            st.markdown(st.session_state.summary_response)
            st.divider()
            
            col_a, col_b = st.columns(2)
            with col_a:
                create_audio_player(st.session_state.summary_response, "summary")
            with col_b:
                if st.button("📋 Copy to Clipboard", use_container_width=True):
                    st.success("✅ Copied!")

def show_quiz_page():
    st.markdown('<h1 class="section-header">❓ Quiz Center</h1>', unsafe_allow_html=True)
    
    if not st.session_state.pdf_uploaded:
        st.warning("📤 Please upload a PDF first!")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("### ⚙️ Quiz Settings")
        quiz_type = st.selectbox("Quiz Type:", ["Multiple Choice", "True/False", "Short Answer"])
        num_questions = st.slider("Number of Questions:", 5, 20, 10, 5)
        difficulty = st.select_slider("Difficulty:", options=list(DIFFICULTY_LEVELS.keys()), value="Intermediate")
        include_answers = st.checkbox("Include Answers", value=False)
        
        generate_quiz = st.button("✨ Generate Quiz", type="primary", use_container_width=True)
    
    with col1:
        if generate_quiz:
            with st.spinner("Creating quiz..."):
                try:
                    genai.configure(api_key=st.session_state.api_key)
                    model = genai.GenerativeModel('gemini-2.0-flash-exp')
                    
                    if not include_answers and quiz_type in ["Multiple Choice", "True/False"]:
                        prompt = f"""Create {num_questions} {quiz_type} questions. Format:
Q1: [question]
{"A) B) C) D)" if quiz_type == "Multiple Choice" else ""}
CORRECT: [answer]

Content: {st.session_state.pdf_content[:15000]}"""
                    else:
                        prompt = f"Create {num_questions} {quiz_type} questions {'with answers' if include_answers else ''}:\n\n{st.session_state.pdf_content[:15000]}"
                    
                    response = model.generate_content(prompt)
                    st.session_state.quiz_response = response.text
                    st.session_state.quiz_type = quiz_type
                    st.session_state.include_answers = include_answers
                    st.session_state.quiz_submitted = False
                    st.session_state.quiz_answers = {}
                    
                except Exception as e:
                    st.error(f"Error: {e}")
        
        if 'quiz_response' in st.session_state:
            if not st.session_state.include_answers and st.session_state.quiz_type in ["Multiple Choice", "True/False"]:
                display_interactive_quiz()
            else:
                st.markdown(st.session_state.quiz_response)

def display_interactive_quiz():
    quiz_text = st.session_state.quiz_response
    quiz_type = st.session_state.quiz_type
    
    questions = []
    lines = quiz_text.strip().split('\n')
    current_q = {}
    
    for line in lines:
        line = line.strip()
        if line.startswith('Q') and ':' in line:
            if current_q:
                questions.append(current_q)
            current_q = {'question': line.split(':', 1)[1].strip(), 'options': [], 'correct': ''}
        elif line.startswith(('A)', 'B)', 'C)', 'D)')):
            current_q['options'].append(line)
        elif line.startswith('CORRECT:'):
            current_q['correct'] = line.split(':', 1)[1].strip()
    
    if current_q:
        questions.append(current_q)
    
    if not st.session_state.quiz_submitted:
        for i, q in enumerate(questions):
            st.markdown(f"""
                <div class="quiz-question">
                    <h4>Question {i+1}</h4>
                    <p style="font-size: 16px; margin: 16px 0;">{q['question']}</p>
                </div>
            """, unsafe_allow_html=True)
            
            if quiz_type == "Multiple Choice":
                answer = st.radio("Select your answer:", options=q['options'], key=f"q_{i}", label_visibility="collapsed", index=None)
                st.session_state.quiz_answers[i] = answer[0] if answer else None
            else:
                answer = st.radio("Select your answer:", options=["True", "False"], key=f"q_{i}", label_visibility="collapsed", index=None)
                st.session_state.quiz_answers[i] = answer
        
        if st.button("📝 Submit Quiz", type="primary", use_container_width=True):
            st.session_state.quiz_submitted = True
            st.session_state.quiz_questions = questions
            st.session_state.quizzes_completed += 1
            st.rerun()
    else:
        correct_count = 0
        total = len(st.session_state.quiz_questions)
        
        for i, q in enumerate(st.session_state.quiz_questions):
            user_answer = st.session_state.quiz_answers.get(i, '')
            correct_answer = q['correct']
            is_correct = (user_answer == correct_answer) or (user_answer and user_answer[0] == correct_answer)
            
            if is_correct:
                correct_count += 1
            
            status_class = "correct" if is_correct else "incorrect"
            status_icon = "✅" if is_correct else "❌"
            
            st.markdown(f"""
                <div class="quiz-question {status_class}">
                    <h4>{status_icon} Question {i+1}</h4>
                    <p style="font-size: 16px; margin: 16px 0;">{q['question']}</p>
                    <p><strong>Your Answer:</strong> {user_answer if user_answer else "Not answered"}</p>
                    <p><strong>Correct Answer:</strong> {correct_answer}</p>
                </div>
            """, unsafe_allow_html=True)
        
        score_percent = (correct_count / total) * 100
        st.success(f"Your Score: {correct_count}/{total} ({score_percent:.0f}%)")
        
        if st.button("🔄 Try Another Quiz", use_container_width=True):
            st.session_state.quiz_submitted = False
            st.session_state.quiz_answers = {}
            del st.session_state.quiz_response
            st.rerun()

def show_flashcards_page():
    st.markdown('<h1 class="section-header">🗂️ AI Flashcards</h1>', unsafe_allow_html=True)
    
    if not st.session_state.pdf_uploaded:
        st.warning("📤 Upload PDF first!")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("### ⚙️ Settings")
        num_cards = st.slider("Number of Cards:", 5, 30, 10, 5)
        difficulty = st.select_slider("Difficulty:", options=list(DIFFICULTY_LEVELS.keys()), value="Intermediate")
        
        if st.button("✨ Generate Flashcards", type="primary", use_container_width=True):
            with st.spinner("Creating flashcards..."):
                try:
                    genai.configure(api_key=st.session_state.api_key)
                    model = genai.GenerativeModel('gemini-2.0-flash-exp')
                    
                    prompt = f"""Create {num_cards} flashcards. Format:
FRONT: [question]
BACK: [answer]

Content: {st.session_state.pdf_content[:15000]}"""
                    
                    response = model.generate_content(prompt)
                    
                    cards = []
                    lines = response.text.strip().split('\n')
                    current_card = {}
                    
                    for line in lines:
                        if line.startswith('FRONT:'):
                            current_card = {'front': line.replace('FRONT:', '').strip()}
                        elif line.startswith('BACK:'):
                            current_card['back'] = line.replace('BACK:', '').strip()
                            cards.append(current_card)
                    
                    st.session_state.flashcards = cards
                    st.session_state.current_flashcard = 0
                    
                except Exception as e:
                    st.error(f"Error: {e}")
    
    with col1:
        if st.session_state.flashcards:
            idx = st.session_state.current_flashcard
            card = st.session_state.flashcards[idx]
            
            st.markdown(f"""
                <div style="background: white; border: 2px solid #ff6b35; border-radius: 16px; padding: 40px; text-align: center; min-height: 200px;">
                    <h3>Question</h3>
                    <p style="font-size: 18px; margin: 20px 0;">{card['front']}</p>
                </div>
            """, unsafe_allow_html=True)
            
            if st.button("🔄 Show Answer", use_container_width=True):
                st.markdown(f"""
                    <div style="background: #f0fdf4; border: 2px solid #10b981; border-radius: 16px; padding: 40px; text-align: center; margin-top: 20px;">
                        <h3>Answer</h3>
                        <p style="font-size: 18px; margin: 20px 0;">{card['back']}</p>
                    </div>
                """, unsafe_allow_html=True)
            
            col_a, col_b, col_c = st.columns([1, 2, 1])
            
            with col_a:
                if st.button("⬅️ Previous", disabled=(idx == 0)):
                    st.session_state.current_flashcard -= 1
                    st.rerun()
            
            with col_b:
                st.markdown(f"<p style='text-align: center;'>Card {idx + 1} of {len(st.session_state.flashcards)}</p>", unsafe_allow_html=True)
            
            with col_c:
                if st.button("Next ➡️", disabled=(idx == len(st.session_state.flashcards) - 1)):
                    st.session_state.current_flashcard += 1
                    st.rerun()

def show_mindmap_page():
    st.markdown('<h1 class="section-header">🧠 Mind Maps</h1>', unsafe_allow_html=True)
    
    if not st.session_state.pdf_uploaded:
        st.warning("📤 Upload PDF first!")
        return
    
    if st.button("✨ Generate Mind Map", type="primary"):
        with st.spinner("Creating mind map..."):
            try:
                data = generate_mindmap_data(st.session_state.pdf_content, st.session_state.api_key)
                if data:
                    fig = create_mindmap_visualization_v2(data)
                    if fig:
                        st.plotly_chart(fig, use_container_width=True)
            except Exception as e:
                st.error(f"Error: {e}")

def show_chat_page():
    st.markdown('<h1 class="section-header">💬 AI Chat</h1>', unsafe_allow_html=True)
    
    # Welcome message
    st.markdown("""
        <div class="chat-message ai">
            <span class="chat-avatar">🤖</span>
            <div style="display: inline-block; vertical-align: middle; width: calc(100% - 60px);">
                <p>Hello! I'm your AI study assistant. Ask me anything about your materials!</p>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Chat input
    text_question = st.text_input("Ask anything...", key="text_input", label_visibility="collapsed", 
                                placeholder="Type your question here...")
    
    # Send button
    send_btn = st.button("Send", use_container_width=True, type="primary")
    
    # Handle text input
    if send_btn and text_question:
        with st.spinner("Thinking..."):
            try:
                genai.configure(api_key=st.session_state.api_key)
                model = genai.GenerativeModel('gemini-2.0-flash-exp')
                
                prompt = f"Answer: {text_question}\n\nContext: {st.session_state.pdf_content[:10000] if st.session_state.pdf_content else 'No document'}"
                response = model.generate_content(prompt)
                
                st.session_state.chat_history.append({
                    'question': text_question,
                    'answer': response.text,
                    'time': datetime.now().strftime("%I:%M %p")
                })
                st.rerun()
                
            except Exception as e:
                st.error(f"Error: {e}")
    for idx, chat in enumerate(st.session_state.chat_history[-5:]):
        # Generate a unique ID using both index and timestamp
        unique_id = f"chat_{idx}_{chat['time'].replace(' ', '_').replace(':', '')}"
        
        st.markdown(f"""\
            <div class="chat-message ai">\
                <span class="chat-avatar">🤖</span>\
                <div style="display: inline-block; vertical-align: middle; width: calc(100% - 60px);">\
                    <p><strong>Q:</strong> {chat['question']}</p>\
                    <p>{chat['answer']}</p>\
                    <p style="color: hsl(0 0% 45.1%); font-size: 12px; margin-top: 8px;">{chat['time']}</p>\
                </div>\
            </div>\
        """, unsafe_allow_html=True)
        
        # Add voice playback for answer with unique ID
        create_audio_player(chat['answer'], unique_id)

def show_photo_solver_page():
    st.markdown('<h1 class="section-header">📸 AI Photo Solver</h1>', unsafe_allow_html=True)
    st.info("Upload photos of problems for instant solutions")
    
    uploaded_img = st.file_uploader("Upload problem photo", type=['jpg', 'jpeg', 'png'])
    
    if uploaded_img:
        st.image(uploaded_img, width=400)
        
        if st.button("🔍 Solve Problem", type="primary"):
            with st.spinner("Analyzing..."):
                try:
                    genai.configure(api_key=st.session_state.api_key)
                    model = genai.GenerativeModel('gemini-2.0-flash-exp')
                    
                    img = Image.open(uploaded_img)
                    prompt = f"Solve this problem step-by-step. Context: {st.session_state.pdf_content[:5000] if st.session_state.pdf_content else 'No context'}"
                    
                    response = model.generate_content([prompt, img])
                    st.markdown("### 💡 Solution")
                    st.markdown(response.text)
                except Exception as e:
                    st.markdown("**Learning Hub**")
    
    if st.button("🏠 Dashboard", use_container_width=True):
        st.session_state.page = 'dashboard'
        st.rerun()
    
    if st.button("📄 Summary", use_container_width=True):
        st.session_state.page = 'summary'
        st.rerun()
    
    if st.button("❓ Quiz Center", use_container_width=True):
        st.session_state.page = 'quiz'
        st.rerun()
    
    if st.button("🗂️ Flashcards", use_container_width=True):
        st.session_state.page = 'flashcards'
        st.rerun()
    
    if st.button("🧠 Mind Maps", use_container_width=True):
        st.session_state.page = 'mindmap'
        st.rerun()
    
    if st.button("💬 AI Chat", use_container_width=True):
        st.session_state.page = 'chat'
        st.rerun()
    
    if st.button("📸 Photo Solver", use_container_width=True):
        st.session_state.page = 'photo_solver'
        st.rerun()

# --- MAIN ---
def main():
    show_sidebar()
    
    if st.session_state.page == 'dashboard':
        show_dashboard()
    elif st.session_state.page == 'summary':
        show_summary_page()
    elif st.session_state.page == 'quiz':
        show_quiz_page()
    elif st.session_state.page == 'flashcards':
        show_flashcards_page()
    elif st.session_state.page == 'mindmap':
        show_mindmap_page()
    elif st.session_state.page == 'chat':
        show_chat_page()
    elif st.session_state.page == 'photo_solver':
        show_photo_solver_page()

if __name__ == "__main__":
    main()
