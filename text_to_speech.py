# text_to_speech.py
"""
Text-to-Speech Module
Converts text responses to audio using Google Text-to-Speech.
"""

from gtts import gTTS
import io
import streamlit as st

def text_to_speech(text, lang='en'):
    """
    Convert text to speech audio.
    
    Args:
        text: The text to convert to speech
        lang: Language code (default: 'en')
        
    Returns:
        BytesIO: Audio file in memory
    """
    try:
        # Create gTTS object
        tts = gTTS(text=text, lang=lang, slow=False)
        
        # Save to BytesIO object
        audio_fp = io.BytesIO()
        tts.write_to_fp(audio_fp)
        audio_fp.seek(0)
        
        return audio_fp
    
    except Exception as e:
        st.error(f"Error generating speech: {e}")
        return None

def create_audio_player(text, key_suffix=""):
    """
    Create an audio player widget for text-to-speech.
    
    Args:
        text: The text to convert and play
        key_suffix: Unique suffix for the widget key
    """
    if text and len(text.strip()) > 0:
        # Limit text length for TTS (gTTS has character limits)
        max_chars = 5000
        if len(text) > max_chars:
            text = text[:max_chars] + "..."
            st.caption(f"⚠️ Text truncated to {max_chars} characters for audio generation.")
        
        if st.button(f"🔊 Listen to Response", key=f"tts_btn_{key_suffix}"):
            with st.spinner("Generating audio..."):
                audio_fp = text_to_speech(text)
                if audio_fp:
                    st.audio(audio_fp, format='audio/mp3')
