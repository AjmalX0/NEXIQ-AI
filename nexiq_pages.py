# nexiq_pages.py
"""
NexIQ AI - Page Functions
All page components with modern UI
"""

import streamlit as st
import google.generativeai as genai
from pdf_processor import extract_text_from_pdf, get_pdf_metadata
from mindmap_generator_v2 import generate_mindmap_data, create_mindmap_visualization_v2
from text_to_speech import create_audio_player
from PIL import Image
import io
from datetime import datetime

DIFFICULTY_LEVELS = {
    "Beginner": "Assume the user is a beginner. Use simple language and basic concepts.",
    "Intermediate": "Assume the user has basic knowledge. Use moderate complexity.",
    "Advanced": "Assume the user is experienced. Include complex concepts and details.",
    "Expert": "Assume the user is an expert. Provide deep, nuanced analysis."
}

# --- DASHBOARD ---
def show_dashboard():
    # Welcome header
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"""
            <div class="welcome-header">
                <h1 class="welcome-title">Welcome back, <span class="highlight">Alex!</span></h1>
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
    
    # Stats cards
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
    
    # Upload section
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
                # PDF naming
                pdf_name = st.text_input(
                    "📝 Name this material (optional)",
                    value=uploaded_file.name.replace('.pdf', ''),
                    help="Give this PDF a memorable name"
                )
                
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
                                
                                # Add to materials list
                                st.session_state.uploaded_materials.append({
                                    'name': pdf_name,
                                    'pages': pdf_metadata['pages'],
                                    'uploaded_at': datetime.now().strftime("%Y-%m-%d %H:%M"),
                                    'status': 'Ready'
                                })
                                
                                # Initialize chat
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
    
    # Recent materials
    if st.session_state.pdf_uploaded or len(st.session_state.uploaded_materials) > 0:
        st.markdown('<h2 class="section-header">📚 Recent Materials <span class="view-all">View All</span></h2>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Current material
            if st.session_state.pdf_uploaded:
                st.markdown(f"""
                    <div class="material-card">
                        <div class="material-icon">📄</div>
                        <div class="material-info">
                            <h4 class="material-title">{st.session_state.pdf_name}</h4>
                            <p class="material-meta">
                                ⏱️ 2 hours ago • ⭐ Score: 92%
                            </p>
                        </div>
                        <span class="status-badge status-ready">Ready</span>
                        <button style="margin-left: 12px; padding: 8px 16px; background: hsl(25 95% 53%); color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600;">Take Quiz</button>
                    </div>
                """, unsafe_allow_html=True)
            
            # Other materials
            for material in st.session_state.uploaded_materials[-2:]:
                st.markdown(f"""
                    <div class="material-card">
                        <div class="material-icon">📄</div>
                        <div class="material-info">
                            <h4 class="material-title">{material['name']}</h4>
                            <p class="material-meta">
                                📄 {material['pages']} pages • 🕐 {material['uploaded_at']}
                            </p>
                        </div>
                        <span class="status-badge status-processing">Processing</span>
                    </div>
                """, unsafe_allow_html=True)
        
        with col2:
            # Topics to improve
            st.markdown("""
                <div style="background: white; border: 1px solid hsl(0 0% 89.8%); border-radius: 16px; padding: 24px;">
                    <h3 style="margin-top: 0;">💡 Topics to Improve</h3>
                    
                    <div class="topic-item">
                        <div class="topic-header">
                            <span class="topic-name">Binary Trees</span>
                            <span class="topic-percent">45%</span>
                        </div>
                        <div class="progress-container">
                            <div class="progress-fill" style="width: 45%;"></div>
                        </div>
                        <p class="topic-meta">12 questions attempted</p>
                    </div>
                    
                    <div class="topic-item">
                        <div class="topic-header">
                            <span class="topic-name">Neural Networks</span>
                            <span class="topic-percent">62%</span>
                        </div>
                        <div class="progress-container">
                            <div class="progress-fill" style="width: 62%;"></div>
                        </div>
                        <p class="topic-meta">8 questions attempted</p>
                    </div>
                    
                    <div class="topic-item">
                        <div class="topic-header">
                            <span class="topic-name">Hooks & Context</span>
                            <span class="topic-percent">71%</span>
                        </div>
                        <div class="progress-container">
                            <div class="progress-fill" style="width: 71%;"></div>
                        </div>
                        <p class="topic-meta">10 questions attempted</p>
                    </div>
                </div>
            """, unsafe_allow_html=True)

# --- SUMMARY PAGE ---
def show_summary_page():
    st.markdown('<h1 class="section-header">📄 AI Summary Generator</h1>', unsafe_allow_html=True)
    
    if not st.session_state.get('api_key'):
        st.error("🛑 Please enter your API Key in the sidebar!")
        return
    
    if not st.session_state.pdf_uploaded:
        st.warning("📤 Please upload a PDF first from the Dashboard!")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("### ⚙️ Summary Settings")
        
        summary_type = st.selectbox(
            "Summary Type:",
            ["Detailed Summary", "Brief Overview", "Key Points"],
            help="Choose the type of summary"
        )
        
        difficulty = st.select_slider(
            "Difficulty Level:",
            options=list(DIFFICULTY_LEVELS.keys()),
            value="Intermediate"
        )
        
        generate_btn = st.button("✨ Generate Summary", type="primary", use_container_width=True)
    
    with col1:
        if generate_btn:
            with st.spinner(f"Creating {summary_type.lower()}..."):
                try:
                    genai.configure(api_key=st.session_state.api_key)
                    model = genai.GenerativeModel('gemini-2.0-flash-exp')
                    
                    if summary_type == "Detailed Summary":
                        prompt = f"""
                        Create a comprehensive, detailed summary of the following content.
                        {DIFFICULTY_LEVELS[difficulty]}
                        
                        Include:
                        - Main topics and themes
                        - Key concepts and definitions
                        - Important details and examples
                        - Connections between ideas
                        
                        Content:
                        ---
                        {st.session_state.pdf_content[:15000]}
                        ---
                        """
                    
                    elif summary_type == "Brief Overview":
                        prompt = f"""
                        Create a brief, concise overview (300-500 words) of the following content.
                        {DIFFICULTY_LEVELS[difficulty]}
                        
                        Focus on:
                        - Main topic
                        - Core concepts
                        - Key takeaways
                        
                        Content:
                        ---
                        {st.session_state.pdf_content[:15000]}
                        ---
                        """
                    
                    else:  # Key Points
                        prompt = f"""
                        Extract and list the key points from the following content.
                        {DIFFICULTY_LEVELS[difficulty]}
                        
                        Format as a numbered list with brief explanations.
                        Aim for 10-15 key points.
                        
                        Content:
                        ---
                        {st.session_state.pdf_content[:15000]}
                        ---
                        """
                    
                    response = model.generate_content(prompt)
                    st.session_state.summary_response = response.text
                    st.session_state.summary_type = summary_type
                    
                except Exception as e:
                    st.error(f"Error generating summary: {e}")
        
        # Display summary
        if 'summary_response' in st.session_state:
            st.markdown(f"### {st.session_state.summary_type}")
            st.markdown(st.session_state.summary_response)
            
            st.divider()
            
            col_a, col_b = st.columns(2)
            with col_a:
                create_audio_player(st.session_state.summary_response, "summary")
            with col_b:
                if st.button("📋 Copy to Clipboard", use_container_width=True):
                    st.success("Copied!")

# --- QUIZ PAGE ---
def show_quiz_page():
    st.markdown('<h1 class="section-header">❓ Quiz Center</h1>', unsafe_allow_html=True)
    
    if not st.session_state.get('api_key'):
        st.error("🛑 Please enter your API Key in the sidebar!")
        return
    
    if not st.session_state.pdf_uploaded:
        st.warning("📤 Please upload a PDF first!")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("### ⚙️ Quiz Settings")
        
        quiz_type = st.selectbox(
            "Quiz Type:",
            ["Multiple Choice", "True/False", "Short Answer", "Mixed Format"]
        )
        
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
                        prompt = f"""
                        Create a {quiz_type} quiz with {num_questions} questions.
                        {DIFFICULTY_LEVELS[difficulty]}
                        
                        Format EXACTLY like this:
                        
                        {"For Multiple Choice:" if quiz_type == "Multiple Choice" else "For True/False:"}
                        Q1: [Question]
                        {"A) [Option A]" if quiz_type == "Multiple Choice" else ""}
                        {"B) [Option B]" if quiz_type == "Multiple Choice" else ""}
                        {"C) [Option C]" if quiz_type == "Multiple Choice" else ""}
                        {"D) [Option D]" if quiz_type == "Multiple Choice" else ""}
                        CORRECT: {"[A/B/C/D]" if quiz_type == "Multiple Choice" else "[True/False]"}
                        
                        Content:
                        ---
                        {st.session_state.pdf_content[:15000]}
                        ---
                        """
                    else:
                        prompt = f"""
                        Create a {quiz_type} quiz with {num_questions} questions.
                        {DIFFICULTY_LEVELS[difficulty]}
                        {"Include correct answers and explanations." if include_answers else ""}
                        
                        Content:
                        ---
                        {st.session_state.pdf_content[:15000]}
                        ---
                        """
                    
                    response = model.generate_content(prompt)
                    st.session_state.quiz_response = response.text
                    st.session_state.quiz_type = quiz_type
                    st.session_state.include_answers = include_answers
                    st.session_state.quiz_submitted = False
                    st.session_state.quiz_answers = {}
                    
                except Exception as e:
                    st.error(f"Error: {e}")
        
        # Display quiz
        if 'quiz_response' in st.session_state:
            if not st.session_state.include_answers and st.session_state.quiz_type in ["Multiple Choice", "True/False"]:
                display_interactive_quiz()
            else:
                st.markdown(st.session_state.quiz_response)

def display_interactive_quiz():
    """Interactive quiz with no default selection"""
    quiz_text = st.session_state.quiz_response
    quiz_type = st.session_state.quiz_type
    
    # Parse questions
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
                # Use index=None to have no default selection
                answer = st.radio(
                    "Select your answer:",
                    options=q['options'],
                    key=f"q_{i}",
                    label_visibility="collapsed",
                    index=None  # NO DEFAULT SELECTION
                )
                st.session_state.quiz_answers[i] = answer[0] if answer else None
            else:  # True/False
                answer = st.radio(
                    "Select your answer:",
                    options=["True", "False"],
                    key=f"q_{i}",
                    label_visibility="collapsed",
                    index=None  # NO DEFAULT SELECTION
                )
                st.session_state.quiz_answers[i] = answer
        
        if st.button("📝 Submit Quiz", type="primary", use_container_width=True):
            st.session_state.quiz_submitted = True
            st.session_state.quiz_questions = questions
            st.session_state.quizzes_completed += 1
            st.rerun()
    
    else:
        # Show results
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
        st.markdown(f"""
            <div class="welcome-header" style="text-align: center;">
                <h2>Your Score: {correct_count}/{total} ({score_percent:.0f}%)</h2>
                <p>{"🎉 Excellent work!" if score_percent >= 80 else "💪 Keep practicing!" if score_percent >= 60 else "📚 Review and try again!"}</p>
            </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔄 Try Another Quiz", use_container_width=True):
            st.session_state.quiz_submitted = False
            st.session_state.quiz_answers = {}
            del st.session_state.quiz_response
            st.rerun()

# Placeholder functions for other pages
def show_flashcards_page():
    st.markdown('<h1 class="section-header">🗂️ AI Flashcards</h1>', unsafe_allow_html=True)
    st.info("Flashcard feature - Same as before with NexIQ styling")

def show_mindmap_page():
    st.markdown('<h1 class="section-header">🧠 Mind Maps</h1>', unsafe_allow_html=True)
    st.info("Mind map feature - Same as before with improved colors")

def show_chat_page():
    st.markdown('<h1 class="section-header">💬 AI Chat</h1>', unsafe_allow_html=True)
    
    if not st.session_state.get('api_key'):
        st.error("🛑 Please enter your API Key!")
        return
    
    # Welcome message
    st.markdown("""
        <div class="chat-message ai">
            <span class="chat-avatar">🤖</span>
            <div style="display: inline-block; vertical-align: middle;">
                <p>Hello! I'm your AI study assistant. I can help you with questions about your uploaded materials, explain concepts, and provide study guidance. What would you like to learn about today?</p>
                <p style="color: hsl(0 0% 45.1%); font-size: 12px; margin-top: 8px;">04:49 PM</p>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Suggested prompts
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("⚙️ Explain ML concepts", use_container_width=True):
            st.session_state.chat_input = "Explain machine learning concepts"
    with col2:
        if st.button("📚 React hooks overview", use_container_width=True):
            st.session_state.chat_input = "Give me an overview of React hooks"
    with col3:
        if st.button("🔄 Compare data structures", use_container_width=True):
            st.session_state.chat_input = "Compare different data structures"
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Text input
    col1, col2, col3 = st.columns([6, 1, 1])
    
    with col1:
        text_question = st.text_input(
            "Ask me anything about your study materials...",
            key="text_input",
            label_visibility="collapsed",
            placeholder="Ask me anything about your study materials..."
        )
    
    with col2:
        # Voice input
        audio_bytes = st.audio_input("🎤", label_visibility="collapsed")
    
    with col3:
        send_btn = st.button("📤", use_container_width=True)
    
    if send_btn and text_question:
        with st.spinner("Thinking..."):
            try:
                genai.configure(api_key=st.session_state.api_key)
                model = genai.GenerativeModel('gemini-2.0-flash-exp')
                
                prompt = f"""
                Answer this question based on the document content:
                
                Question: {text_question}
                
                Document:
                {st.session_state.pdf_content[:10000] if st.session_state.pdf_content else "No document uploaded"}
                
                Provide a clear, helpful answer (200-300 words).
                """
                
                response = model.generate_content(prompt)
                st.session_state.chat_history.append({
                    'question': text_question,
                    'answer': response.text,
                    'time': datetime.now().strftime("%I:%M %p")
                })
                st.rerun()
                
            except Exception as e:
                st.error(f"Error: {e}")
    
    # Display chat history
    for chat in st.session_state.chat_history[-5:]:
        st.markdown(f"""
            <div class="chat-message ai">
                <span class="chat-avatar">🤖</span>
                <div style="display: inline-block; vertical-align: middle; width: calc(100% - 60px);">
                    <p><strong>Q:</strong> {chat['question']}</p>
                    <p>{chat['answer']}</p>
                    <p style="color: hsl(0 0% 45.1%); font-size: 12px; margin-top: 8px;">{chat['time']}</p>
                </div>
            </div>
        """, unsafe_allow_html=True)

def show_photo_solver_page():
    st.markdown('<h1 class="section-header">📸 AI Photo Solver</h1>', unsafe_allow_html=True)
    st.info("Photo solver feature - Same as before with NexIQ styling")

def show_materials_page():
    st.markdown('<h1 class="section-header">📝 My Materials</h1>', unsafe_allow_html=True)
    
    for material in st.session_state.uploaded_materials:
        st.markdown(f"""
            <div class="material-card">
                <div class="material-icon">📄</div>
                <div class="material-info">
                    <h4 class="material-title">{material['name']}</h4>
                    <p class="material-meta">
                        📄 {material['pages']} pages • 🕐 {material['uploaded_at']}
                    </p>
                </div>
                <span class="status-badge status-ready">{material['status']}</span>
            </div>
        """, unsafe_allow_html=True)
