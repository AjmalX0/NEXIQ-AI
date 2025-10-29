# pages_functions.py
"""
Page functions for the AI Learning Platform
"""

import streamlit as st
import google.generativeai as genai
from text_to_speech import create_audio_player
from mindmap_generator_v2 import generate_mindmap_data, create_mindmap_visualization_v2
import base64
from PIL import Image
import io

DIFFICULTY_LEVELS = {
    "Beginner": "Assume the user is a beginner. Use simple language and basic concepts.",
    "Intermediate": "Assume the user has basic knowledge. Use moderate complexity.",
    "Advanced": "Assume the user is experienced. Include complex concepts and details.",
    "Expert": "Assume the user is an expert. Provide deep, nuanced analysis."
}

# --- QUIZ PAGE WITH INTERACTIVE FEATURES ---
def show_quiz_page():
    st.markdown("""
        <div class="welcome-header">
            <h1 class="welcome-title">❓ Quiz Center</h1>
            <p class="welcome-subtitle">Test your knowledge with AI-generated quizzes</p>
        </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.get('api_key'):
        st.error("🛑 Please enter your Google AI API Key in the sidebar!")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("### ⚙️ Quiz Settings")
        
        quiz_type = st.selectbox(
            "Quiz Type:",
            ["Multiple Choice", "True/False", "Short Answer", "Mixed Format"],
            help="Select the type of quiz questions"
        )
        
        num_questions = st.slider(
            "Number of Questions:",
            min_value=5,
            max_value=20,
            value=10,
            step=5
        )
        
        difficulty = st.select_slider(
            "Difficulty Level:",
            options=list(DIFFICULTY_LEVELS.keys()),
            value="Intermediate"
        )
        
        include_answers = st.checkbox("Include Answers", value=False)
        
        generate_quiz = st.button("✨ Generate Quiz", type="primary", use_container_width=True)
    
    with col1:
        if generate_quiz:
            with st.spinner("Creating your quiz..."):
                try:
                    genai.configure(api_key=st.session_state.api_key)
                    model = genai.GenerativeModel('gemini-2.0-flash-exp')
                    
                    # Different prompts for interactive vs non-interactive
                    if not include_answers and quiz_type in ["Multiple Choice", "True/False"]:
                        # Interactive mode
                        prompt = f"""
                        Create a {quiz_type} quiz with {num_questions} questions based on the following content.
                        {DIFFICULTY_LEVELS[difficulty]}
                        
                        IMPORTANT: Format each question EXACTLY like this:
                        
                        For Multiple Choice:
                        Q1: [Question text]
                        A) [Option A]
                        B) [Option B]
                        C) [Option C]
                        D) [Option D]
                        CORRECT: [A/B/C/D]
                        
                        For True/False:
                        Q1: [Question text]
                        CORRECT: [True/False]
                        
                        Content:
                        ---
                        {st.session_state.pdf_content[:15000]}
                        ---
                        """
                    else:
                        # Regular mode with answers
                        prompt = f"""
                        Create a {quiz_type} quiz with {num_questions} questions based on the following content.
                        {DIFFICULTY_LEVELS[difficulty]}
                        
                        Requirements:
                        - Questions should cover different aspects of the content
                        - Make questions clear and unambiguous
                        - {"Include correct answers and brief explanations" if include_answers else "Do not include answers"}
                        
                        Format each question clearly with proper numbering.
                        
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
                    st.error(f"Error generating quiz: {e}")
        
        # Display quiz
        if 'quiz_response' in st.session_state:
            quiz_text = st.session_state.quiz_response
            quiz_type = st.session_state.get('quiz_type', 'Multiple Choice')
            include_answers = st.session_state.get('include_answers', True)
            
            # Interactive quiz for MCQ and True/False without answers
            if not include_answers and quiz_type in ["Multiple Choice", "True/False"]:
                display_interactive_quiz(quiz_text, quiz_type)
            else:
                # Regular display
                st.markdown(quiz_text)
                st.divider()
                create_audio_player(quiz_text, "quiz")

def display_interactive_quiz(quiz_text, quiz_type):
    """Display interactive quiz with answer checking"""
    
    # Parse quiz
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
    
    # Display questions
    if not st.session_state.quiz_submitted:
        for i, q in enumerate(questions):
            st.markdown(f"""
                <div class="quiz-container">
                    <h4>Question {i+1}</h4>
                    <p style="font-size: 16px; margin: 16px 0;">{q['question']}</p>
                </div>
            """, unsafe_allow_html=True)
            
            if quiz_type == "Multiple Choice":
                answer = st.radio(
                    "Select your answer:",
                    options=q['options'],
                    key=f"q_{i}",
                    label_visibility="collapsed"
                )
                st.session_state.quiz_answers[i] = answer[0] if answer else None
            else:  # True/False
                answer = st.radio(
                    "Select your answer:",
                    options=["True", "False"],
                    key=f"q_{i}",
                    label_visibility="collapsed"
                )
                st.session_state.quiz_answers[i] = answer
        
        if st.button("📝 Submit Quiz", type="primary", use_container_width=True):
            st.session_state.quiz_submitted = True
            st.session_state.quiz_questions = questions
            st.rerun()
    
    else:
        # Show results
        correct_count = 0
        total = len(questions)
        
        for i, q in enumerate(st.session_state.quiz_questions):
            user_answer = st.session_state.quiz_answers.get(i, '')
            correct_answer = q['correct']
            
            is_correct = (user_answer == correct_answer) or (user_answer and user_answer[0] == correct_answer)
            
            if is_correct:
                correct_count += 1
            
            status_icon = "✅" if is_correct else "❌"
            status_color = "#10b981" if is_correct else "#ef4444"
            
            st.markdown(f"""
                <div class="quiz-container" style="border-left: 4px solid {status_color};">
                    <h4>{status_icon} Question {i+1}</h4>
                    <p style="font-size: 16px; margin: 16px 0;">{q['question']}</p>
                    <p><strong>Your Answer:</strong> {user_answer}</p>
                    <p><strong>Correct Answer:</strong> {correct_answer}</p>
                </div>
            """, unsafe_allow_html=True)
        
        # Score
        score_percent = (correct_count / total) * 100
        st.markdown(f"""
            <div class="welcome-header">
                <h2>Your Score: {correct_count}/{total} ({score_percent:.0f}%)</h2>
                <p>{"🎉 Excellent work!" if score_percent >= 80 else "💪 Keep practicing!" if score_percent >= 60 else "📚 Review the material and try again!"}</p>
            </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔄 Try Another Quiz", use_container_width=True):
            st.session_state.quiz_submitted = False
            st.session_state.quiz_answers = {}
            del st.session_state.quiz_response
            st.session_state.quizzes_completed += 1
            st.rerun()

# --- MINDMAP PAGE WITH IMPROVED COLORS ---
def show_mindmap_page():
    st.markdown("""
        <div class="welcome-header">
            <h1 class="welcome-title">🧠 Mind Maps</h1>
            <p class="welcome-subtitle">Visual learning & concept mapping</p>
        </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.get('api_key'):
        st.error("🛑 Please enter your Google AI API Key in the sidebar!")
        return
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="feature-card" style="text-align: center;">
                <div class="feature-icon icon-orange" style="margin: 0 auto;">🤖</div>
                <h3>AI Auto-Generate</h3>
                <p>Upload notes to create mind maps automatically</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="feature-card" style="text-align: center;">
                <div class="feature-icon icon-green" style="margin: 0 auto;">➕</div>
                <h3>Create Manually</h3>
                <p>Build your own custom mind map from scratch</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="feature-card" style="text-align: center;">
                <div class="feature-icon icon-purple" style="margin: 0 auto;">📚</div>
                <h3>Use Template</h3>
                <p>Start with pre-built templates for quick setup</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("✨ Generate Mind Map from PDF", type="primary", use_container_width=True):
        with st.spinner("Creating mind map..."):
            try:
                mindmap_data = generate_mindmap_data(st.session_state.pdf_content, st.session_state.api_key)
                
                if mindmap_data:
                    st.session_state.mindmap_data = mindmap_data
                    fig = create_mindmap_visualization_v2(mindmap_data)
                    
                    if fig:
                        st.plotly_chart(fig, use_container_width=True)
                        
                        # Show text summary
                        with st.expander("📋 Mind Map Structure"):
                            st.markdown(f"### {mindmap_data['main_topic']}")
                            for branch in mindmap_data['branches']:
                                st.markdown(f"**{branch['name']}**")
                                for sub in branch['sub_concepts']:
                                    st.markdown(f"  - {sub}")
            
            except Exception as e:
                st.error(f"Error generating mind map: {e}")
    
    elif 'mindmap_data' in st.session_state:
        fig = create_mindmap_visualization_v2(st.session_state.mindmap_data)
        if fig:
            st.plotly_chart(fig, use_container_width=True)

# --- PHOTO SOLVER PAGE ---
def show_photo_solver_page():
    st.markdown("""
        <div class="welcome-header">
            <h1 class="welcome-title">📸 AI Photo Solver</h1>
            <p class="welcome-subtitle">Upload photos of problems for instant solutions</p>
        </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.get('api_key'):
        st.error("🛑 Please enter your Google AI API Key in the sidebar!")
        return
    
    st.markdown("""
        <div class="upload-section">
            <div class="feature-icon icon-green" style="margin: 0 auto 20px;">📷</div>
            <h2>Upload a Problem Photo</h2>
            <p style="color: #6b7280; margin: 16px 0;">
                Take a photo of any math, physics, or chemistry problem and get instant step-by-step solutions
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        uploaded_image = st.file_uploader(
            "Upload from Gallery",
            type=['jpg', 'jpeg', 'png'],
            help="Upload an image of the problem"
        )
    
    with col2:
        camera_image = st.camera_input("Take Photo")
    
    image_to_process = uploaded_image or camera_image
    
    if image_to_process:
        st.image(image_to_process, caption="Uploaded Problem", use_column_width=True)
        
        if st.button("🔍 Solve Problem", type="primary", use_container_width=True):
            with st.spinner("Analyzing problem..."):
                try:
                    genai.configure(api_key=st.session_state.api_key)
                    model = genai.GenerativeModel('gemini-2.0-flash-exp')
                    
                    # Open and process image
                    image = Image.open(image_to_process)
                    
                    prompt = f"""
                    Analyze this problem image and provide a detailed solution.
                    
                    Based on the PDF content context:
                    {st.session_state.pdf_content[:5000] if st.session_state.pdf_content else "No context available"}
                    
                    Please provide:
                    1. Problem Statement (what the question is asking)
                    2. Step-by-Step Solution (detailed steps)
                    3. Final Answer
                    4. Explanation (why this approach works)
                    
                    Format your response clearly with headers.
                    """
                    
                    response = model.generate_content([prompt, image])
                    st.session_state.photo_solution = response.text
                    
                except Exception as e:
                    st.error(f"Error solving problem: {e}")
        
        if 'photo_solution' in st.session_state:
            st.markdown("### 💡 Solution")
            st.markdown(st.session_state.photo_solution)
            
            st.divider()
            create_audio_player(st.session_state.photo_solution, "photo_solution")
    
    st.markdown("""
        <br>
        <div class="feature-card">
            <p style="text-align: center; color: #6b7280;">
                <strong>Supports:</strong> Math equations, Physics problems, Chemistry formulas, and more
            </p>
        </div>
    """, unsafe_allow_html=True)

# --- FLASHCARDS PAGE ---
def show_flashcards_page():
    st.markdown("""
        <div class="welcome-header">
            <h1 class="welcome-title">🗂️ Flashcards</h1>
            <p class="welcome-subtitle">Master concepts with AI-generated flashcards</p>
        </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.get('api_key'):
        st.error("🛑 Please enter your Google AI API Key in the sidebar!")
        return
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("### ⚙️ Flashcard Settings")
        
        num_cards = st.slider(
            "Number of Cards:",
            min_value=5,
            max_value=30,
            value=10,
            step=5
        )
        
        difficulty = st.select_slider(
            "Difficulty:",
            options=list(DIFFICULTY_LEVELS.keys()),
            value="Intermediate"
        )
        
        if st.button("✨ Generate Flashcards", type="primary", use_container_width=True):
            with st.spinner("Creating flashcards..."):
                try:
                    genai.configure(api_key=st.session_state.api_key)
                    model = genai.GenerativeModel('gemini-2.0-flash-exp')
                    
                    prompt = f"""
                    Create {num_cards} flashcards based on the following content.
                    {DIFFICULTY_LEVELS[difficulty]}
                    
                    Format EXACTLY like this for each card:
                    CARD1_FRONT: [Question or concept]
                    CARD1_BACK: [Answer or explanation]
                    
                    CARD2_FRONT: [Question or concept]
                    CARD2_BACK: [Answer or explanation]
                    
                    Continue for all {num_cards} cards.
                    
                    Content:
                    ---
                    {st.session_state.pdf_content[:15000]}
                    ---
                    """
                    
                    response = model.generate_content(prompt)
                    
                    # Parse flashcards
                    cards = []
                    lines = response.text.strip().split('\n')
                    current_card = {}
                    
                    for line in lines:
                        if '_FRONT:' in line:
                            if current_card:
                                cards.append(current_card)
                            current_card = {'front': line.split(':', 1)[1].strip()}
                        elif '_BACK:' in line:
                            current_card['back'] = line.split(':', 1)[1].strip()
                    
                    if current_card:
                        cards.append(current_card)
                    
                    st.session_state.flashcards = cards
                    st.session_state.current_flashcard = 0
                    
                except Exception as e:
                    st.error(f"Error generating flashcards: {e}")
    
    with col1:
        if st.session_state.flashcards:
            cards = st.session_state.flashcards
            current = st.session_state.current_flashcard
            
            if current < len(cards):
                card = cards[current]
                
                # Flashcard display
                col_prev, col_card, col_next = st.columns([1, 3, 1])
                
                with col_prev:
                    if current > 0:
                        if st.button("⬅️ Previous", use_container_width=True):
                            st.session_state.current_flashcard -= 1
                            st.rerun()
                
                with col_card:
                    st.markdown(f"""
                        <div class="flashcard">
                            <div style="text-align: center; padding: 40px;">
                                <h3 style="color: #667eea; margin-bottom: 20px;">Question</h3>
                                <p style="font-size: 20px; line-height: 1.6;">{card['front']}</p>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    if st.button("🔄 Show Answer", use_container_width=True):
                        st.markdown(f"""
                            <div class="flashcard" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;">
                                <div style="text-align: center; padding: 40px;">
                                    <h3 style="margin-bottom: 20px;">Answer</h3>
                                    <p style="font-size: 18px; line-height: 1.6;">{card['back']}</p>
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                
                with col_next:
                    if current < len(cards) - 1:
                        if st.button("Next ➡️", use_container_width=True):
                            st.session_state.current_flashcard += 1
                            st.rerun()
                
                st.markdown(f"""
                    <p style="text-align: center; color: #6b7280; margin-top: 20px;">
                        Card {current + 1} of {len(cards)}
                    </p>
                """, unsafe_allow_html=True)

# --- CHAT PAGE ---
def show_chat_page():
    st.markdown("""
        <div class="welcome-header">
            <h1 class="welcome-title">🗣️ AI Chat</h1>
            <p class="welcome-subtitle">Ask questions about your document</p>
        </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.get('api_key'):
        st.error("🛑 Please enter your Google AI API Key in the sidebar!")
        return
    
    # Voice Q&A section similar to original but with better UI
    st.markdown("### 🎤 Voice Questions")
    
    if 'chat_session' in st.session_state:
        audio_bytes = st.audio_input("Record your question:")
        
        if audio_bytes is not None:
            if st.button("🔍 Get Answer", type="primary"):
                with st.spinner("Processing your question..."):
                    try:
                        raw_audio_bytes = audio_bytes.getvalue()
                        audio_part = {"mime_type": "audio/wav", "data": raw_audio_bytes}
                        
                        prompt = [
                            f"""You are an expert tutor. Answer the user's question based on this document.
                            
                            Document content:
                            {st.session_state.pdf_content[:10000]}
                            
                            Provide a clear, detailed answer (200-300 words).
                            """,
                            audio_part
                        ]
                        
                        response = st.session_state.chat_session.send_message(prompt)
                        st.session_state.audio_answer = response.text
                        
                    except Exception as e:
                        st.error(f"Error: {e}")
    
    if 'audio_answer' in st.session_state:
        st.markdown("### 💬 Answer")
        st.markdown(st.session_state.audio_answer)
        
        st.divider()
        create_audio_player(st.session_state.audio_answer, "answer")

# --- MATERIALS PAGE ---
def show_materials_page():
    st.markdown("""
        <div class="welcome-header">
            <h1 class="welcome-title">📝 My Materials</h1>
            <p class="welcome-subtitle">Manage your uploaded documents</p>
        </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.pdf_uploaded:
        st.markdown(f"""
            <div class="material-card">
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                            width: 60px; height: 60px; border-radius: 16px; 
                            display: flex; align-items: center; justify-content: center;
                            margin-right: 20px; font-size: 32px;">
                    📄
                </div>
                <div style="flex: 1;">
                    <h3 style="margin: 0;">{st.session_state.pdf_metadata.get('title', 'Document')}</h3>
                    <p style="margin: 8px 0 0 0; color: #6b7280;">
                        {st.session_state.pdf_metadata['pages']} pages • Uploaded recently
                    </p>
                    <div class="progress-bar" style="margin-top: 12px;">
                        <div class="progress-fill" style="width: 75%;"></div>
                    </div>
                    <p style="margin: 4px 0 0 0; color: #6b7280; font-size: 13px;">75% completed</p>
                </div>
                <div>
                    <span class="badge badge-success">Active</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
