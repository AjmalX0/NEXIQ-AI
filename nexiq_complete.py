# nexiq_complete.py
"""
NexIQ AI - Complete Smart Learning Platform
All-in-one file with modern orange/white UI
"""

import streamlit as st
import google.generativeai as genai
from pdf_processor import extract_text_from_pdf, get_pdf_metadata
from mindmap_generator_v2 import generate_mindmap_data, create_mindmap_visualization_v2
from text_to_speech import create_audio_player
from PIL import Image
import io
from datetime import datetime

# PAGE CONFIG
st.set_page_config(
    page_title="NexIQ AI - Smart Learning",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# MODERN CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    * { font-family: 'Inter', sans-serif; }
    
    #MainMenu, footer, header {visibility: hidden;}
    
    .main { background: white; padding: 2rem; }
    
    [data-testid="stSidebar"] {
        background: #fafafa;
        border-right: 1px solid #e5e5e5;
    }
    
    /* Stats cards */
    .stat-card {
        background: white;
        border: 1px solid #e5e5e5;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
    }
    
    .stat-icon {
        font-size: 32px;
        margin-bottom: 8px;
    }
    
    .stat-number {
        font-size: 28px;
        font-weight: 700;
        color: #171717;
        margin: 8px 0;
    }
    
    .stat-label {
        color: #737373;
        font-size: 13px;
    }
    
    .stat-badge {
        background: #ff6b35;
        color: white;
        padding: 4px 12px;
        border-radius: 12px;
        font-size: 11px;
        font-weight: 600;
        display: inline-block;
        margin-top: 8px;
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
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(255, 107, 53, 0.3);
    }
    
    /* Upload box */
    .upload-box {
        border: 2px dashed #e5e5e5;
        border-radius: 12px;
        padding: 40px;
        text-align: center;
        background: #fafafa;
    }
    
    /* Material card */
    .material-card {
        background: white;
        border: 1px solid #e5e5e5;
        border-radius: 12px;
        padding: 16px;
        margin: 12px 0;
        display: flex;
        align-items: center;
        gap: 12px;
    }
    
    .material-icon {
        width: 48px;
        height: 48px;
        background: linear-gradient(135deg, #ff6b35, #ff8c5a);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24px;
    }
    
    /* Quiz question */
    .quiz-box {
        background: white;
        border: 1px solid #e5e5e5;
        border-radius: 12px;
        padding: 20px;
        margin: 12px 0;
    }
    
    .quiz-box.correct {
        border-left: 4px solid #10b981;
        background: #f0fdf4;
    }
    
    .quiz-box.incorrect {
        border-left: 4px solid #ef4444;
        background: #fef2f2;
    }
    
    /* Progress bar */
    .progress-bar {
        background: #f5f5f5;
        border-radius: 8px;
        height: 8px;
        overflow: hidden;
    }
    
    .progress-fill {
        background: linear-gradient(90deg, #ff6b35, #ff8c5a);
        height: 100%;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

# SESSION STATE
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
if 'quiz_answers' not in st.session_state:
    st.session_state.quiz_answers = {}
if 'quiz_submitted' not in st.session_state:
    st.session_state.quiz_submitted = False
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

DIFFICULTY_LEVELS = {
    "Beginner": "Simple language, basic concepts",
    "Intermediate": "Moderate complexity",
    "Advanced": "Complex concepts and details",
    "Expert": "Deep, nuanced analysis"
}

# SIDEBAR
with st.sidebar:
    st.markdown("""
        <div style="display: flex; align-items: center; gap: 12px; padding: 16px 0; margin-bottom: 24px;">
            <div style="width: 40px; height: 40px; background: linear-gradient(135deg, #ff6b35, #ff8c5a); 
                        border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 24px;">
                🎓
            </div>
            <div>
                <h2 style="margin: 0; font-size: 20px; font-weight: 700;">NexIQ AI</h2>
                <p style="margin: 0; font-size: 12px; color: #737373;">Smart Learning</p>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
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
        st.session_state.page = 'photo'
        st.rerun()
    
    st.divider()
    
    api_key = st.text_input("🔑 API Key", type="password", key="api_key", placeholder="Enter Google AI API Key")
    
    if api_key:
        st.success("✅ API Key Active")
    
    if st.session_state.pdf_uploaded:
        st.divider()
        st.info(f"📄 **{st.session_state.pdf_name}**\n\n{st.session_state.pdf_metadata['pages']} pages")
        
        if st.button("🔄 New Document", use_container_width=True):
            st.session_state.pdf_uploaded = False
            st.session_state.page = 'dashboard'
            st.rerun()

# DASHBOARD PAGE
if st.session_state.page == 'dashboard':
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"""
            <div style="background: white; border: 1px solid #e5e5e5; border-radius: 12px; padding: 24px; margin-bottom: 24px;">
                <h1 style="margin: 0; font-size: 32px;">Welcome back, <span style="color: #ff6b35;">Alex!</span></h1>
                <p style="color: #737373; margin: 8px 0 0 0;">Ready to continue your learning journey? You're on a 7-day streak! 🔥</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div style="background: white; border: 1px solid #e5e5e5; border-radius: 12px; padding: 24px; text-align: center; margin-bottom: 24px;">
                <div style="font-size: 36px; font-weight: 800; color: #ff6b35;">2450</div>
                <div style="color: #737373; font-size: 14px;">Total Points</div>
            </div>
        """, unsafe_allow_html=True)
    
    # Stats
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">📚</div>
                <div class="stat-number">{st.session_state.materials_count}</div>
                <div class="stat-label">Materials Uploaded</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">🎯</div>
                <div class="stat-number">{st.session_state.quizzes_completed}</div>
                <div class="stat-label">Quizzes Completed</div>
                <span class="stat-badge">+5 today</span>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        avg = 85 if st.session_state.quizzes_completed > 0 else 0
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">📈</div>
                <div class="stat-number">{avg}%</div>
                <div class="stat-label">Average Score</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        rank = 3 if st.session_state.quizzes_completed > 0 else '-'
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">🏆</div>
                <div class="stat-number">#{rank}</div>
                <div class="stat-label">Global Rank</div>
                <span class="stat-badge">Top 5%</span>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Upload section
    if not st.session_state.pdf_uploaded:
        st.markdown("## 📤 Upload Learning Material")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("""
                <div class="upload-box">
                    <h2 style="margin: 0 0 8px 0;">📄 Upload Your PDF</h2>
                    <p style="color: #737373;">Upload any PDF document to start learning</p>
                </div>
            """, unsafe_allow_html=True)
            
            uploaded_file = st.file_uploader("Choose PDF", type=['pdf'], label_visibility="collapsed")
            
            if uploaded_file:
                pdf_name = st.text_input("📝 Name this material", value=uploaded_file.name.replace('.pdf', ''))
                
                if st.button("✨ Process PDF", type="primary", use_container_width=True):
                    if not st.session_state.get('api_key'):
                        st.error("🛑 Enter API Key in sidebar!")
                    else:
                        with st.spinner("Processing..."):
                            content = extract_text_from_pdf(uploaded_file)
                            if content:
                                uploaded_file.seek(0)
                                metadata = get_pdf_metadata(uploaded_file)
                                
                                st.session_state.pdf_content = content
                                st.session_state.pdf_metadata = metadata
                                st.session_state.pdf_name = pdf_name
                                st.session_state.pdf_uploaded = True
                                st.session_state.materials_count += 1
                                
                                genai.configure(api_key=st.session_state.api_key)
                                model = genai.GenerativeModel('gemini-2.0-flash-exp')
                                st.session_state.chat_session = model.start_chat()
                                
                                st.success("✅ PDF processed!")
                                st.rerun()
        
        with col2:
            st.markdown("""
                <div style="background: white; border: 1px solid #e5e5e5; border-radius: 12px; padding: 20px;">
                    <h3 style="margin-top: 0;">💡 Quick Tips</h3>
                    <ul style="color: #737373; line-height: 1.8;">
                        <li>Use text-based PDFs</li>
                        <li>Name your materials</li>
                        <li>Smaller files process faster</li>
                        <li>Try all features</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)
    
    # Current material
    if st.session_state.pdf_uploaded:
        st.markdown("## 📚 Current Material")
        
        st.markdown(f"""
            <div class="material-card">
                <div class="material-icon">📄</div>
                <div style="flex: 1;">
                    <h4 style="margin: 0; font-size: 16px; font-weight: 600;">{st.session_state.pdf_name}</h4>
                    <p style="margin: 4px 0 0 0; color: #737373; font-size: 13px;">
                        {st.session_state.pdf_metadata['pages']} pages • Ready to learn
                    </p>
                </div>
                <span style="background: #fef3c7; color: #92400e; padding: 6px 16px; border-radius: 20px; font-size: 12px; font-weight: 600;">Ready</span>
            </div>
        """, unsafe_allow_html=True)

# SUMMARY PAGE
elif st.session_state.page == 'summary':
    st.markdown("# 📄 AI Summary Generator")
    
    if not st.session_state.get('api_key'):
        st.error("🛑 Enter API Key in sidebar!")
    elif not st.session_state.pdf_uploaded:
        st.warning("📤 Upload a PDF first!")
    else:
        col1, col2 = st.columns([2, 1])
        
        with col2:
            st.markdown("### ⚙️ Settings")
            summary_type = st.selectbox("Type:", ["Detailed Summary", "Brief Overview", "Key Points"])
            difficulty = st.select_slider("Difficulty:", options=list(DIFFICULTY_LEVELS.keys()), value="Intermediate")
            
            if st.button("✨ Generate", type="primary", use_container_width=True):
                with st.spinner("Creating summary..."):
                    try:
                        genai.configure(api_key=st.session_state.api_key)
                        model = genai.GenerativeModel('gemini-2.0-flash-exp')
                        
                        if summary_type == "Key Points":
                            prompt = f"Extract 10-15 key points from this content as a numbered list:\n\n{st.session_state.pdf_content[:15000]}"
                        elif summary_type == "Brief Overview":
                            prompt = f"Create a brief 300-500 word overview:\n\n{st.session_state.pdf_content[:15000]}"
                        else:
                            prompt = f"Create a comprehensive detailed summary:\n\n{st.session_state.pdf_content[:15000]}"
                        
                        response = model.generate_content(prompt)
                        st.session_state.summary_response = response.text
                    except Exception as e:
                        st.error(f"Error: {e}")
        
        with col1:
            if 'summary_response' in st.session_state:
                st.markdown(st.session_state.summary_response)
                st.divider()
                create_audio_player(st.session_state.summary_response, "summary")

# QUIZ PAGE
elif st.session_state.page == 'quiz':
    st.markdown("# ❓ Quiz Center")
    
    if not st.session_state.get('api_key'):
        st.error("🛑 Enter API Key!")
    elif not st.session_state.pdf_uploaded:
        st.warning("📤 Upload PDF first!")
    else:
        col1, col2 = st.columns([2, 1])
        
        with col2:
            st.markdown("### ⚙️ Settings")
            quiz_type = st.selectbox("Type:", ["Multiple Choice", "True/False", "Short Answer"])
            num_q = st.slider("Questions:", 5, 20, 10, 5)
            difficulty = st.select_slider("Difficulty:", options=list(DIFFICULTY_LEVELS.keys()), value="Intermediate")
            include_ans = st.checkbox("Include Answers", value=False)
            
            if st.button("✨ Generate Quiz", type="primary", use_container_width=True):
                with st.spinner("Creating quiz..."):
                    try:
                        genai.configure(api_key=st.session_state.api_key)
                        model = genai.GenerativeModel('gemini-2.0-flash-exp')
                        
                        if not include_ans and quiz_type in ["Multiple Choice", "True/False"]:
                            prompt = f"""Create {num_q} {quiz_type} questions. Format:
Q1: [question]
{"A) B) C) D)" if quiz_type == "Multiple Choice" else ""}
CORRECT: [answer]

Content: {st.session_state.pdf_content[:15000]}"""
                        else:
                            prompt = f"Create {num_q} {quiz_type} questions {'with answers' if include_ans else ''}:\n\n{st.session_state.pdf_content[:15000]}"
                        
                        response = model.generate_content(prompt)
                        st.session_state.quiz_response = response.text
                        st.session_state.quiz_type = quiz_type
                        st.session_state.include_answers = include_ans
                        st.session_state.quiz_submitted = False
                        st.session_state.quiz_answers = {}
                    except Exception as e:
                        st.error(f"Error: {e}")
        
        with col1:
            if 'quiz_response' in st.session_state:
                if not st.session_state.include_answers and st.session_state.quiz_type in ["Multiple Choice", "True/False"]:
                    # Interactive quiz
                    questions = []
                    lines = st.session_state.quiz_response.strip().split('\n')
                    current_q = {}
                    
                    for line in lines:
                        line = line.strip()
                        if line.startswith('Q') and ':' in line:
                            if current_q:
                                questions.append(current_q)
                            current_q = {'q': line.split(':', 1)[1].strip(), 'opts': [], 'correct': ''}
                        elif line.startswith(('A)', 'B)', 'C)', 'D)')):
                            current_q['opts'].append(line)
                        elif line.startswith('CORRECT:'):
                            current_q['correct'] = line.split(':', 1)[1].strip()
                    
                    if current_q:
                        questions.append(current_q)
                    
                    if not st.session_state.quiz_submitted:
                        for i, q in enumerate(questions):
                            st.markdown(f"""
                                <div class="quiz-box">
                                    <h4>Question {i+1}</h4>
                                    <p>{q['q']}</p>
                                </div>
                            """, unsafe_allow_html=True)
                            
                            if st.session_state.quiz_type == "Multiple Choice":
                                ans = st.radio("Select:", q['opts'], key=f"q_{i}", label_visibility="collapsed", index=None)
                                st.session_state.quiz_answers[i] = ans[0] if ans else None
                            else:
                                ans = st.radio("Select:", ["True", "False"], key=f"q_{i}", label_visibility="collapsed", index=None)
                                st.session_state.quiz_answers[i] = ans
                        
                        if st.button("📝 Submit Quiz", type="primary", use_container_width=True):
                            st.session_state.quiz_submitted = True
                            st.session_state.quiz_questions = questions
                            st.session_state.quizzes_completed += 1
                            st.rerun()
                    else:
                        # Results
                        correct = 0
                        for i, q in enumerate(st.session_state.quiz_questions):
                            user_ans = st.session_state.quiz_answers.get(i, '')
                            correct_ans = q['correct']
                            is_correct = (user_ans == correct_ans) or (user_ans and user_ans[0] == correct_ans)
                            
                            if is_correct:
                                correct += 1
                            
                            st.markdown(f"""
                                <div class="quiz-box {'correct' if is_correct else 'incorrect'}">
                                    <h4>{'✅' if is_correct else '❌'} Question {i+1}</h4>
                                    <p>{q['q']}</p>
                                    <p><strong>Your:</strong> {user_ans or 'Not answered'}</p>
                                    <p><strong>Correct:</strong> {correct_ans}</p>
                                </div>
                            """, unsafe_allow_html=True)
                        
                        score = (correct / len(st.session_state.quiz_questions)) * 100
                        st.success(f"Score: {correct}/{len(st.session_state.quiz_questions)} ({score:.0f}%)")
                        
                        if st.button("🔄 New Quiz", use_container_width=True):
                            st.session_state.quiz_submitted = False
                            st.session_state.quiz_answers = {}
                            del st.session_state.quiz_response
                            st.rerun()
                else:
                    st.markdown(st.session_state.quiz_response)

# AI CHAT PAGE
elif st.session_state.page == 'chat':
    st.markdown("# 💬 AI Chat")
    
    if not st.session_state.get('api_key'):
        st.error("🛑 Enter API Key!")
    else:
        st.markdown("""
            <div style="background: white; border: 1px solid #e5e5e5; border-left: 4px solid #ff6b35; border-radius: 12px; padding: 20px; margin: 16px 0;">
                <p>Hello! I'm your AI study assistant. Ask me anything about your materials!</p>
            </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("⚙️ Explain ML concepts", use_container_width=True):
                pass
        with col2:
            if st.button("📚 React hooks", use_container_width=True):
                pass
        with col3:
            if st.button("🔄 Compare structures", use_container_width=True):
                pass
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([5, 1])
        
        with col1:
            text_q = st.text_input("Ask anything...", key="text_q", label_visibility="collapsed", placeholder="Ask me anything...")
        
        with col2:
            if st.button("📤 Send", use_container_width=True):
                if text_q:
                    with st.spinner("Thinking..."):
                        try:
                            genai.configure(api_key=st.session_state.api_key)
                            model = genai.GenerativeModel('gemini-2.0-flash-exp')
                            
                            prompt = f"Answer: {text_q}\n\nContext: {st.session_state.pdf_content[:10000] if st.session_state.pdf_content else 'No document'}"
                            response = model.generate_content(prompt)
                            
                            st.session_state.chat_history.append({
                                'q': text_q,
                                'a': response.text,
                                'time': datetime.now().strftime("%I:%M %p")
                            })
                            st.rerun()
                        except Exception as e:
                            st.error(f"Error: {e}")
        
        for chat in st.session_state.chat_history[-5:]:
            st.markdown(f"""
                <div style="background: white; border: 1px solid #e5e5e5; border-left: 4px solid #ff6b35; border-radius: 12px; padding: 20px; margin: 16px 0;">
                    <p><strong>Q:</strong> {chat['q']}</p>
                    <p>{chat['a']}</p>
                    <p style="color: #737373; font-size: 12px; margin-top: 8px;">{chat['time']}</p>
                </div>
            """, unsafe_allow_html=True)

# OTHER PAGES
elif st.session_state.page == 'mindmap':
    st.markdown("# 🧠 Mind Maps")
    if st.session_state.pdf_uploaded and st.session_state.get('api_key'):
        if st.button("✨ Generate Mind Map", type="primary"):
            with st.spinner("Creating..."):
                try:
                    data = generate_mindmap_data(st.session_state.pdf_content, st.session_state.api_key)
                    if data:
                        fig = create_mindmap_visualization_v2(data)
                        if fig:
                            st.plotly_chart(fig, use_container_width=True)
                except Exception as e:
                    st.error(f"Error: {e}")
    else:
        st.warning("Upload PDF and enter API key first!")

elif st.session_state.page == 'photo':
    st.markdown("# 📸 AI Photo Solver")
    st.info("Upload photos of problems for instant solutions")
    
    if st.session_state.get('api_key'):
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
                        st.error(f"Error: {e}")
    else:
        st.error("Enter API key first!")

elif st.session_state.page == 'flashcards':
    st.markdown("# 🗂️ Flashcards")
    st.info("AI-generated flashcards coming soon!")

else:
    st.markdown("# 🏠 Dashboard")
    st.info("Select a page from the sidebar")
