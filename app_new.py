# app_new.py
"""
AI Learning Platform - Premium Edition
A comprehensive, beautifully designed learning platform with advanced features
"""

import streamlit as st
import google.generativeai as genai
from pdf_processor import extract_text_from_pdf, get_pdf_metadata
from mindmap_generator import generate_mindmap_data, create_mindmap_visualization_v2
from text_to_speech import create_audio_player
import plotly.graph_objects as go
from datetime import datetime
import json
import base64
from PIL import Image
import io

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="StudyAI - Smart Learning",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- PREMIUM CSS STYLING ---
st.markdown("""
    <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        /* Global Styles */
        * {
            font-family: 'Inter', sans-serif;
        }
        
        .main {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }
        
        /* Hide Streamlit branding */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #1e3c72 0%, #2a5298 100%);
            padding: 2rem 1rem;
        }
        
        [data-testid="stSidebar"] .css-1d391kg {
            color: white;
        }
        
        /* Sidebar Navigation Buttons */
        .nav-button {
            background: rgba(255, 255, 255, 0.1);
            border: none;
            border-radius: 12px;
            padding: 12px 20px;
            color: white;
            text-align: left;
            width: 100%;
            margin: 8px 0;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 15px;
            font-weight: 500;
        }
        
        .nav-button:hover {
            background: rgba(255, 255, 255, 0.2);
            transform: translateX(5px);
        }
        
        .nav-button.active {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        }
        
        /* Stats Cards */
        .stat-card {
            background: white;
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            border: 1px solid rgba(0, 0, 0, 0.05);
        }
        
        .stat-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
        }
        
        .stat-number {
            font-size: 36px;
            font-weight: 700;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0;
        }
        
        .stat-label {
            color: #6b7280;
            font-size: 14px;
            font-weight: 500;
            margin-top: 8px;
        }
        
        /* Feature Cards */
        .feature-card {
            background: white;
            border-radius: 20px;
            padding: 32px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
            transition: all 0.3s ease;
            border: 2px solid transparent;
            height: 100%;
        }
        
        .feature-card:hover {
            border-color: #667eea;
            transform: translateY(-8px);
            box-shadow: 0 15px 50px rgba(102, 126, 234, 0.2);
        }
        
        .feature-icon {
            width: 60px;
            height: 60px;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 28px;
            margin-bottom: 20px;
        }
        
        .icon-orange {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        }
        
        .icon-green {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        }
        
        .icon-purple {
            background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        }
        
        .icon-blue {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        
        /* Upload Section */
        .upload-section {
            background: white;
            border-radius: 24px;
            padding: 48px;
            text-align: center;
            border: 3px dashed #e5e7eb;
            transition: all 0.3s ease;
        }
        
        .upload-section:hover {
            border-color: #667eea;
            background: #f9fafb;
        }
        
        /* Buttons */
        .stButton>button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 12px 32px;
            font-weight: 600;
            font-size: 15px;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
        }
        
        /* Welcome Header */
        .welcome-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 32px;
            border-radius: 20px;
            margin-bottom: 32px;
            box-shadow: 0 10px 40px rgba(102, 126, 234, 0.3);
        }
        
        .welcome-title {
            font-size: 32px;
            font-weight: 700;
            margin: 0;
        }
        
        .welcome-subtitle {
            font-size: 16px;
            opacity: 0.9;
            margin-top: 8px;
        }
        
        /* Quiz Container */
        .quiz-container {
            background: white;
            border-radius: 16px;
            padding: 24px;
            margin: 16px 0;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        }
        
        /* Flashcard */
        .flashcard {
            background: white;
            border-radius: 16px;
            padding: 32px;
            min-height: 200px;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
            cursor: pointer;
            transition: transform 0.6s;
            transform-style: preserve-3d;
        }
        
        .flashcard:hover {
            transform: rotateY(180deg);
        }
        
        /* Recent Materials */
        .material-card {
            background: white;
            border-radius: 16px;
            padding: 20px;
            margin: 12px 0;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            display: flex;
            align-items: center;
            transition: all 0.3s ease;
        }
        
        .material-card:hover {
            transform: translateX(8px);
            box-shadow: 0 6px 25px rgba(0, 0, 0, 0.12);
        }
        
        /* Progress Bar */
        .progress-bar {
            background: #e5e7eb;
            border-radius: 10px;
            height: 8px;
            overflow: hidden;
            margin: 8px 0;
        }
        
        .progress-fill {
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            height: 100%;
            border-radius: 10px;
            transition: width 0.3s ease;
        }
        
        /* Badge */
        .badge {
            display: inline-block;
            padding: 6px 16px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: 600;
            margin: 4px;
        }
        
        .badge-success {
            background: #d1fae5;
            color: #065f46;
        }
        
        .badge-warning {
            background: #fef3c7;
            color: #92400e;
        }
        
        .badge-info {
            background: #dbeafe;
            color: #1e40af;
        }
        
        /* Input Fields */
        .stTextInput>div>div>input {
            border-radius: 12px;
            border: 2px solid #e5e7eb;
            padding: 12px;
            transition: all 0.3s ease;
        }
        
        .stTextInput>div>div>input:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        /* Landing Page */
        .landing-hero {
            text-align: center;
            padding: 80px 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 24px;
            color: white;
            margin-bottom: 48px;
        }
        
        .hero-title {
            font-size: 56px;
            font-weight: 800;
            margin-bottom: 24px;
            line-height: 1.2;
        }
        
        .hero-subtitle {
            font-size: 20px;
            opacity: 0.95;
            max-width: 600px;
            margin: 0 auto 32px;
        }
        
        .cta-button {
            background: white;
            color: #667eea;
            padding: 16px 48px;
            border-radius: 12px;
            font-size: 18px;
            font-weight: 700;
            border: none;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.2);
        }
        
        .cta-button:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 40px rgba(0, 0, 0, 0.3);
        }
    </style>
""", unsafe_allow_html=True)

# --- SESSION STATE INITIALIZATION ---
if 'page' not in st.session_state:
    st.session_state.page = 'landing'
if 'pdf_uploaded' not in st.session_state:
    st.session_state.pdf_uploaded = False
if 'pdf_content' not in st.session_state:
    st.session_state.pdf_content = None
if 'pdf_metadata' not in st.session_state:
    st.session_state.pdf_metadata = None
if 'materials_count' not in st.session_state:
    st.session_state.materials_count = 0
if 'quizzes_completed' not in st.session_state:
    st.session_state.quizzes_completed = 0
if 'quiz_answers' not in st.session_state:
    st.session_state.quiz_answers = {}
if 'quiz_submitted' not in st.session_state:
    st.session_state.quiz_submitted = False
if 'flashcards' not in st.session_state:
    st.session_state.flashcards = []
if 'current_flashcard' not in st.session_state:
    st.session_state.current_flashcard = 0

# --- DIFFICULTY LEVELS ---
DIFFICULTY_LEVELS = {
    "Beginner": "Assume the user is a beginner. Use simple language and basic concepts.",
    "Intermediate": "Assume the user has basic knowledge. Use moderate complexity.",
    "Advanced": "Assume the user is experienced. Include complex concepts and details.",
    "Expert": "Assume the user is an expert. Provide deep, nuanced analysis."
}

# --- LANDING PAGE ---
def show_landing_page():
    st.markdown("""
        <div class="landing-hero">
            <h1 class="hero-title">🎓 StudyAI</h1>
            <p class="hero-subtitle">
                Transform any PDF into an interactive learning experience with AI-powered 
                summaries, quizzes, mind maps, flashcards, and more!
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon icon-orange">📝</div>
                <h3>Smart Summaries</h3>
                <p>Get AI-generated summaries, briefs, and key points from any document</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon icon-green">❓</div>
                <h3>Interactive Quizzes</h3>
                <p>Practice with auto-generated quizzes and instant feedback</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon icon-purple">🧠</div>
                <h3>Mind Maps</h3>
                <p>Visualize concepts with beautiful, interactive mind maps</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon icon-blue">📸</div>
                <h3>Photo Solver</h3>
                <p>Upload problem photos and get instant step-by-step solutions</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Get Started", use_container_width=True, type="primary"):
            st.session_state.page = 'dashboard'
            st.rerun()

# --- SIDEBAR ---
def show_sidebar():
    with st.sidebar:
        st.markdown("""
            <div style="text-align: center; padding: 20px 0;">
                <h2 style="color: white; margin: 0;">🎓 StudyAI</h2>
                <p style="color: rgba(255,255,255,0.8); font-size: 14px;">Smart Learning</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<hr style='border-color: rgba(255,255,255,0.2);'>", unsafe_allow_html=True)
        
        # API Key Input
        api_key = st.text_input(
            "🔑 Google AI API Key",
            type="password",
            help="Get your key from Google AI Studio",
            key="api_key"
        )
        
        if api_key:
            st.success("✅ API Key Active")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Navigation
        if st.session_state.pdf_uploaded:
            st.markdown("### 📚 Learning Hub")
            
            pages = {
                "🏠 Dashboard": "dashboard",
                "📤 Upload Material": "upload",
                "📝 My Materials": "materials",
                "❓ Quiz Center": "quiz",
                "🗂️ Flashcards": "flashcards",
                "🧠 Mind Maps": "mindmap",
                "📸 Photo Solver": "photo_solver",
                "🗣️ AI Chat": "chat"
            }
            
            for label, page_id in pages.items():
                if st.button(label, key=f"nav_{page_id}", use_container_width=True):
                    st.session_state.page = page_id
                    st.rerun()
            
            st.markdown("<br><hr style='border-color: rgba(255,255,255,0.2);'><br>", unsafe_allow_html=True)
            
            # Document Info
            if st.session_state.pdf_metadata:
                st.markdown("### 📄 Current Document")
                st.write(f"**Pages:** {st.session_state.pdf_metadata['pages']}")
                st.write(f"**Title:** {st.session_state.pdf_metadata.get('title', 'Unknown')[:30]}")
            
            if st.button("🔄 New Document", use_container_width=True):
                st.session_state.pdf_uploaded = False
                st.session_state.page = 'dashboard'
                st.rerun()

# --- DASHBOARD PAGE ---
def show_dashboard():
    # Welcome Header
    st.markdown(f"""
        <div class="welcome-header">
            <h1 class="welcome-title">Welcome back! 👋</h1>
            <p class="welcome-subtitle">Ready to continue your learning journey? Let's make today count! 🔥</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Stats Cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{st.session_state.materials_count}</div>
                <div class="stat-label">Materials Uploaded</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{st.session_state.quizzes_completed}</div>
                <div class="stat-label">Quizzes Completed</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        avg_score = 85 if st.session_state.quizzes_completed > 0 else 0
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{avg_score}%</div>
                <div class="stat-label">Average Score</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">#{3 if st.session_state.quizzes_completed > 0 else '-'}</div>
                <div class="stat-label">Global Rank</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Upload Section if no PDF
    if not st.session_state.pdf_uploaded:
        st.markdown("### 📤 Upload Learning Material")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("""
                <div class="upload-section">
                    <h2>📄 Upload Your PDF</h2>
                    <p style="color: #6b7280; margin: 16px 0;">
                        Upload any PDF document to start your learning journey
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            uploaded_file = st.file_uploader(
                "Choose a PDF file",
                type=['pdf'],
                help="Upload any PDF document"
            )
            
            if uploaded_file is not None:
                if not st.session_state.get('api_key'):
                    st.error("🛑 Please enter your Google AI API Key in the sidebar first!")
                else:
                    with st.spinner("Processing your PDF..."):
                        pdf_content = extract_text_from_pdf(uploaded_file)
                        
                        if pdf_content:
                            uploaded_file.seek(0)
                            pdf_metadata = get_pdf_metadata(uploaded_file)
                            
                            st.session_state.pdf_content = pdf_content
                            st.session_state.pdf_metadata = pdf_metadata
                            st.session_state.pdf_uploaded = True
                            st.session_state.materials_count += 1
                            
                            # Initialize chat session
                            genai.configure(api_key=st.session_state.api_key)
                            model = genai.GenerativeModel('gemini-2.0-flash-exp')
                            st.session_state.chat_session = model.start_chat()
                            
                            st.success("✅ PDF processed successfully!")
                            st.rerun()
        
        with col2:
            st.markdown("""
                <div class="feature-card">
                    <h3>💡 Quick Tips</h3>
                    <ul style="text-align: left; color: #6b7280;">
                        <li>Use clear, text-based PDFs</li>
                        <li>Smaller files process faster</li>
                        <li>Try different difficulty levels</li>
                        <li>Explore all features</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)
    
    # Recent Materials
    if st.session_state.pdf_uploaded:
        st.markdown("### 📚 Current Material")
        
        st.markdown(f"""
            <div class="material-card">
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                            width: 50px; height: 50px; border-radius: 12px; 
                            display: flex; align-items: center; justify-content: center;
                            margin-right: 16px; font-size: 24px;">
                    📄
                </div>
                <div style="flex: 1;">
                    <h4 style="margin: 0; font-size: 18px;">{st.session_state.pdf_metadata.get('title', 'Document')}</h4>
                    <p style="margin: 4px 0 0 0; color: #6b7280; font-size: 14px;">
                        {st.session_state.pdf_metadata['pages']} pages • Uploaded just now
                    </p>
                </div>
                <span class="badge badge-success">Ready</span>
            </div>
        """, unsafe_allow_html=True)

# --- MAIN APP ---
def main():
    if st.session_state.page == 'landing':
        show_landing_page()
    else:
        show_sidebar()
        
        if st.session_state.page == 'dashboard':
            show_dashboard()
        elif st.session_state.page == 'quiz':
            show_quiz_page()
        elif st.session_state.page == 'mindmap':
            show_mindmap_page()
        elif st.session_state.page == 'photo_solver':
            show_photo_solver_page()
        elif st.session_state.page == 'flashcards':
            show_flashcards_page()
        elif st.session_state.page == 'chat':
            show_chat_page()
        elif st.session_state.page == 'materials':
            show_materials_page()

# Additional page functions will be defined next...

if __name__ == "__main__":
    main()
