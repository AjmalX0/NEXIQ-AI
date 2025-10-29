# 🎓 AI Learning Platform

An intelligent, AI-powered learning platform that transforms any PDF document into an interactive learning experience. Powered by Google's Gemini AI, this application provides comprehensive summaries, custom quizzes, interactive mind maps, and voice-activated Q&A features.

## ✨ Key Features

### 📝 Smart Document Processing
- **PDF Upload**: Upload any PDF document to begin learning
- **Intelligent Text Extraction**: Automatically extracts and processes content from PDFs
- **Document Metadata**: View page count, title, and author information

### 📊 Comprehensive Summaries
- **Detailed Summaries**: Get in-depth analysis of your documents
- **Brief Overviews**: Quick 300-500 word summaries
- **Key Points Extraction**: Numbered list of the most important concepts
- **Adjustable Complexity**: Choose from Beginner to Expert difficulty levels

### ❓ Custom Quiz Generation
- **Multiple Quiz Types**: 
  - Multiple Choice
  - True/False
  - Short Answer
  - Mixed Format
- **Customizable Settings**:
  - 5-30 questions per quiz
  - Adjustable difficulty levels
  - Optional answer key with explanations
- **Content-Based**: All questions generated from your uploaded PDF

### 🧠 Interactive Mind Maps
- **Visual Learning**: Transform document content into interactive mind maps
- **AI-Powered Analysis**: Automatically identifies main topics and key concepts
- **Interactive Visualization**: Explore concepts through an engaging visual interface
- **Hierarchical Structure**: Main topic → Branches → Sub-concepts

### 🗣️ Voice-Activated Q&A
- **Audio Questions**: Record questions about your document using your microphone
- **AI Responses**: Get detailed, context-aware answers from Gemini AI
- **Text-to-Speech**: Listen to AI responses as audio
- **Contextual Understanding**: Answers based on your uploaded document

### 🔊 Text-to-Speech
- **Listen to Content**: Convert any AI-generated response to audio
- **Multiple Languages**: Support for various languages
- **Accessibility**: Makes learning accessible for all users

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Google AI Studio API Key ([Get one here](https://aistudio.google.com/app/apikey))

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd ai-python-tutor
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv .venv
```

3. **Activate the virtual environment**
- Windows:
```bash
.venv\Scripts\activate
```
- macOS/Linux:
```bash
source .venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Running the Application

1. **Start the Streamlit app**
```bash
streamlit run main_app.py
```

2. **Open your browser**
The app will automatically open at `http://localhost:8501`

3. **Enter your API Key**
- Get your free API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
- Enter it in the sidebar

4. **Upload a PDF**
- Click the upload button on the dashboard
- Select any PDF document
- Wait for processing to complete

5. **Start Learning!**
- Navigate through different features using the sidebar
- Generate summaries, quizzes, and mind maps
- Ask questions using voice input

## 📚 Features Guide

### Dashboard
- Upload PDFs
- View document information
- Access all features through navigation menu

### Summary & Brief
1. Select summary type (Detailed/Brief/Key Points)
2. Choose complexity level
3. Click "Generate Summary"
4. Listen to the summary using text-to-speech

### Quiz Generator
1. Select quiz type
2. Set number of questions (5-30)
3. Choose difficulty level
4. Toggle answer key on/off
5. Generate and review your quiz

### Mind Map
1. Click "Generate Mind Map"
2. Explore the interactive visualization
3. View the structured outline

### Ask Questions
1. Click the microphone to record your question
2. Click "Get Answer"
3. Read or listen to the AI response
4. Ask follow-up questions as needed

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **AI Model**: Google Gemini 2.0 Flash
- **PDF Processing**: PyPDF2
- **Visualization**: Plotly
- **Text-to-Speech**: gTTS (Google Text-to-Speech)
- **Audio Processing**: pydub

## 📋 Requirements

```
streamlit
google-generativeai
streamlit-extras
PyPDF2
plotly
gtts
pydub
```

## 🔒 Privacy & Security

- **API Key Security**: Your API key is processed in-session only and never stored
- **Local Processing**: All PDF processing happens locally on your machine
- **No Data Storage**: Documents are not saved or transmitted except to Google's AI API for processing

## 🎯 Use Cases

- **Students**: Study from textbooks, research papers, and course materials
- **Professionals**: Learn from technical documentation, reports, and manuals
- **Educators**: Create teaching materials and assessments
- **Researchers**: Analyze and summarize research papers
- **Self-Learners**: Master any topic from PDF resources

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Google Gemini AI for powering the intelligent features
- Streamlit for the amazing web framework
- The open-source community for the excellent libraries

## 📞 Support

For issues, questions, or suggestions, please open an issue on GitHub.

## ☕ Support the Project

If you find this project helpful, consider buying me a coffee!

---

**Built with ❤️ using Google Gemini AI**
