# main_app.py
"""
AI Learning Platform - Main Application
A comprehensive PDF-based learning platform with AI-powered features.
"""

import streamlit as st
import google.generativeai as genai
import os
from pdf_processor import extract_text_from_pdf, get_pdf_metadata, chunk_text
from mindmap_generator import generate_mindmap_data, create_mindmap_visualization
from text_to_speech import create_audio_player
import io

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="AI Learning Platform",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS ---
st.markdown("""
    <style>          
        .block-container {
            padding-top: 1rem;
            padding-bottom: 2rem;
            padding-left: 2rem;
            padding-right: 2rem;
            max-width: 100%;
        }
        
        .stButton>button {
            width: 100%;
        }
        
        .upload-section {
            border: 2px dashed #4ECDC4;
            border-radius: 10px;
            padding: 2rem;
            text-align: center;
            background-color: #f0f8ff;
        }
        
        .feature-card {
            background-color: #ffffff;
            border-radius: 10px;
            padding: 1.5rem;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            margin-bottom: 1rem;
        }
    </style>
    """, unsafe_allow_html=True)

# --- DIFFICULTY LEVELS ---
DIFFICULTY_LEVELS = {
    "Beginner": "Assume the user is a beginner. Focus on fundamental concepts with simple explanations and examples.",
    "Intermediate": "Assume the user understands the basics. Provide moderate complexity with some advanced concepts.",
    "Advanced": "Assume the user is experienced. Include complex concepts, edge cases, and advanced applications.",
    "Expert": "Assume the user is an expert. Provide deep, nuanced analysis with sophisticated examples and challenges."
}

# --- INITIALIZE SESSION STATE ---
if 'pdf_uploaded' not in st.session_state:
    st.session_state.pdf_uploaded = False
if 'pdf_content' not in st.session_state:
    st.session_state.pdf_content = None
if 'pdf_metadata' not in st.session_state:
    st.session_state.pdf_metadata = None
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'dashboard'

# --- SIDEBAR: API KEY AND NAVIGATION ---
with st.sidebar:
    st.title("🎓 AI Learning Platform")
    
    # API Key Input
    api_key = st.text_input(
        "Google AI API Key:",
        type="password",
        help="Get your free API key from Google AI Studio",
        key="api_key"
    )
    
    with st.expander("How to get an API Key"):
        st.markdown("""
        1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
        2. Sign in with your Google account
        3. Click **"Create API key"**
        4. Copy and paste it above
        """)
    
    st.divider()
    
    # Navigation
    if st.session_state.pdf_uploaded:
        st.subheader("📚 Navigation")
        
        pages = {
            "📊 Dashboard": "dashboard",
            "📝 Summary & Brief": "summary",
            "❓ Quiz Generator": "quiz",
            "🧠 Mind Map": "mindmap",
            "🗣️ Ask Questions": "questions"
        }
        
        for label, page_id in pages.items():
            if st.button(label, key=f"nav_{page_id}", use_container_width=True):
                st.session_state.current_page = page_id
                st.rerun()
        
        st.divider()
        
        # PDF Info
        if st.session_state.pdf_metadata:
            st.subheader("📄 Document Info")
            st.write(f"**Pages:** {st.session_state.pdf_metadata['pages']}")
            st.write(f"**Title:** {st.session_state.pdf_metadata['title']}")
        
        if st.button("🔄 Upload New PDF", use_container_width=True):
            # Reset session state
            st.session_state.pdf_uploaded = False
            st.session_state.pdf_content = None
            st.session_state.pdf_metadata = None
            st.session_state.current_page = 'dashboard'
            if 'chat_session' in st.session_state:
                del st.session_state.chat_session
            st.rerun()

# --- MAIN CONTENT AREA ---

# DASHBOARD PAGE
if st.session_state.current_page == 'dashboard' and not st.session_state.pdf_uploaded:
    st.title("🎓 Welcome to AI Learning Platform")
    st.markdown("### Transform any PDF into an interactive learning experience")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>📝 Smart Summaries</h3>
            <p>Get detailed summaries and briefs of your documents</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>❓ Quiz Generation</h3>
            <p>Create custom quizzes based on your content</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h3>🧠 Mind Maps</h3>
            <p>Visualize concepts with interactive mind maps</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    # Upload Section
    st.markdown('<div class="upload-section">', unsafe_allow_html=True)
    st.markdown("### 📤 Upload Your PDF")
    
    uploaded_file = st.file_uploader(
        "Choose a PDF file to begin learning",
        type=['pdf'],
        help="Upload any PDF document to get started"
    )
    
    if uploaded_file is not None:
        if not api_key:
            st.error("🛑 Please enter your Google API Key in the sidebar first!")
        else:
            with st.spinner("Processing your PDF..."):
                # Extract text
                pdf_content = extract_text_from_pdf(uploaded_file)
                
                if pdf_content:
                    # Get metadata
                    uploaded_file.seek(0)  # Reset file pointer
                    pdf_metadata = get_pdf_metadata(uploaded_file)
                    
                    # Store in session state
                    st.session_state.pdf_content = pdf_content
                    st.session_state.pdf_metadata = pdf_metadata
                    st.session_state.pdf_uploaded = True
                    
                    # Initialize chat session
                    genai.configure(api_key=api_key)
                    model = genai.GenerativeModel('gemini-2.0-flash-exp')
                    st.session_state.chat_session = model.start_chat()
                    
                    st.success("✅ PDF processed successfully!")
                    st.rerun()
                else:
                    st.error("Failed to extract text from PDF. Please try another file.")
    
    st.markdown('</div>', unsafe_allow_html=True)

# SUMMARY PAGE
elif st.session_state.current_page == 'summary':
    st.title("📝 Document Summary & Brief")
    
    if not api_key:
        st.error("🛑 Please enter your Google API Key in the sidebar!")
    else:
        col1, col2 = st.columns([2, 1])
        
        with col2:
            summary_type = st.radio(
                "Select Summary Type:",
                ["Detailed Summary", "Brief Overview", "Key Points"],
                help="Choose the type of summary you want"
            )
            
            difficulty = st.select_slider(
                "Complexity Level:",
                options=list(DIFFICULTY_LEVELS.keys()),
                value="Intermediate"
            )
            
            generate_summary = st.button("✨ Generate Summary", type="primary", use_container_width=True)
        
        with col1:
            if generate_summary:
                with st.spinner("Generating summary..."):
                    try:
                        genai.configure(api_key=api_key)
                        model = genai.GenerativeModel('gemini-2.0-flash-exp')
                        
                        if summary_type == "Detailed Summary":
                            prompt = f"""
                            Create a comprehensive, detailed summary of the following content.
                            {DIFFICULTY_LEVELS[difficulty]}
                            
                            Structure your summary with:
                            1. Main Topic/Theme
                            2. Key Concepts (with explanations)
                            3. Important Details
                            4. Conclusions/Takeaways
                            
                            Content:
                            ---
                            {st.session_state.pdf_content[:15000]}
                            ---
                            """
                        elif summary_type == "Brief Overview":
                            prompt = f"""
                            Create a concise overview (300-500 words) of the following content.
                            {DIFFICULTY_LEVELS[difficulty]}
                            
                            Focus on:
                            - Main topic
                            - 3-5 key points
                            - Primary conclusion
                            
                            Content:
                            ---
                            {st.session_state.pdf_content[:15000]}
                            ---
                            """
                        else:  # Key Points
                            prompt = f"""
                            Extract and list the key points from the following content.
                            {DIFFICULTY_LEVELS[difficulty]}
                            
                            Format as a numbered list with brief explanations for each point.
                            Limit to 10-15 most important points.
                            
                            Content:
                            ---
                            {st.session_state.pdf_content[:15000]}
                            ---
                            """
                        
                        response = model.generate_content(prompt)
                        st.session_state.summary_response = response.text
                        
                    except Exception as e:
                        st.error(f"Error generating summary: {e}")
            
            # Display summary
            if 'summary_response' in st.session_state:
                st.markdown(st.session_state.summary_response)
                
                st.divider()
                
                # Text-to-Speech option
                create_audio_player(st.session_state.summary_response, "summary")

# QUIZ PAGE
elif st.session_state.current_page == 'quiz':
    st.title("❓ Quiz Generator")
    
    if not api_key:
        st.error("🛑 Please enter your Google API Key in the sidebar!")
    else:
        col1, col2 = st.columns([2, 1])
        
        with col2:
            st.subheader("Quiz Settings")
            
            quiz_type = st.selectbox(
                "Quiz Type:",
                ["Multiple Choice", "True/False", "Short Answer", "Mixed Format"],
                help="Select the type of quiz questions"
            )
            
            num_questions = st.slider(
                "Number of Questions:",
                min_value=5,
                max_value=30,
                value=10,
                step=5
            )
            
            difficulty = st.select_slider(
                "Difficulty Level:",
                options=list(DIFFICULTY_LEVELS.keys()),
                value="Intermediate"
            )
            
            include_answers = st.checkbox("Include Answers", value=True)
            
            generate_quiz = st.button("✨ Generate Quiz", type="primary", use_container_width=True)
        
        with col1:
            if generate_quiz:
                with st.spinner("Creating your quiz..."):
                    try:
                        genai.configure(api_key=api_key)
                        model = genai.GenerativeModel('gemini-2.0-flash-exp')
                        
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
                        
                    except Exception as e:
                        st.error(f"Error generating quiz: {e}")
            
            # Display quiz
            if 'quiz_response' in st.session_state:
                st.markdown(st.session_state.quiz_response)
                
                st.divider()
                
                # Text-to-Speech option
                create_audio_player(st.session_state.quiz_response, "quiz")

# MIND MAP PAGE
elif st.session_state.current_page == 'mindmap':
    st.title("🧠 Interactive Mind Map")
    
    if not api_key:
        st.error("🛑 Please enter your Google API Key in the sidebar!")
    else:
        if st.button("✨ Generate Mind Map", type="primary"):
            with st.spinner("Creating mind map..."):
                try:
                    mindmap_data = generate_mindmap_data(st.session_state.pdf_content, api_key)
                    
                    if mindmap_data:
                        st.session_state.mindmap_data = mindmap_data
                        fig = create_mindmap_visualization(mindmap_data)
                        
                        if fig:
                            st.plotly_chart(fig, use_container_width=True)
                            
                            # Show text summary of mind map
                            with st.expander("📋 Mind Map Structure"):
                                st.markdown(f"### {mindmap_data['main_topic']}")
                                for branch in mindmap_data['branches']:
                                    st.markdown(f"**{branch['name']}**")
                                    for sub in branch['sub_concepts']:
                                        st.markdown(f"  - {sub}")
                    
                except Exception as e:
                    st.error(f"Error generating mind map: {e}")
        
        elif 'mindmap_data' in st.session_state:
            fig = create_mindmap_visualization(st.session_state.mindmap_data)
            if fig:
                st.plotly_chart(fig, use_container_width=True)

# QUESTIONS PAGE (Audio Q&A)
elif st.session_state.current_page == 'questions':
    st.title("🗣️ Ask Questions About Your Document")
    
    if not api_key:
        st.error("🛑 Please enter your Google API Key in the sidebar!")
    else:
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("🎤 Voice Questions")
            st.caption("Record your question about the document")
            
            if 'chat_session' in st.session_state:
                audio_key = f"audio_recorder_{st.session_state.get('question_count', 0)}"
                
                audio_bytes = st.audio_input(
                    "Record your question:",
                    key=audio_key
                )
                
                if audio_bytes is not None:
                    if st.button("🔍 Get Answer", type="primary"):
                        with st.spinner("Processing your question..."):
                            try:
                                raw_audio_bytes = audio_bytes.getvalue()
                                audio_part = {"mime_type": "audio/wav", "data": raw_audio_bytes}
                                
                                prompt = [
                                    f"""You are an expert tutor. A user is asking a question about the following document.
                                    Listen to their spoken question and provide a clear, detailed answer based on the document content.
                                    
                                    Document content:
                                    {st.session_state.pdf_content[:10000]}
                                    
                                    Provide a comprehensive answer (200-300 words).
                                    """,
                                    audio_part
                                ]
                                
                                response = st.session_state.chat_session.send_message(prompt)
                                st.session_state.audio_answer = response.text
                                
                                # Increment counter
                                if 'question_count' not in st.session_state:
                                    st.session_state.question_count = 0
                                st.session_state.question_count += 1
                                
                            except Exception as e:
                                st.error(f"Error processing question: {e}")
            else:
                st.info("Chat session not initialized. Please go back to dashboard.")
        
        with col2:
            st.subheader("💬 Answer")
            
            if 'audio_answer' in st.session_state:
                st.markdown(st.session_state.audio_answer)
                
                st.divider()
                
                # Text-to-Speech for answer
                create_audio_player(st.session_state.audio_answer, "answer")
                
                if st.button("Clear Answer"):
                    del st.session_state.audio_answer
                    st.rerun()
            else:
                st.info("Record a question to get an answer.")

# FOOTER
st.divider()
st.caption("🎓 AI Learning Platform - Powered by Google Gemini AI")
