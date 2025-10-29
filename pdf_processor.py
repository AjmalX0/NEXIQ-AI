# pdf_processor.py
"""
PDF Processing Module
Handles PDF text extraction and content processing for the learning platform.
"""

import PyPDF2
import io
import streamlit as st

def extract_text_from_pdf(pdf_file):
    """
    Extract text content from an uploaded PDF file.
    
    Args:
        pdf_file: Streamlit UploadedFile object
        
    Returns:
        str: Extracted text from the PDF
    """
    try:
        # Create a PDF reader object
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        
        # Extract text from all pages
        text_content = ""
        total_pages = len(pdf_reader.pages)
        
        for page_num in range(total_pages):
            page = pdf_reader.pages[page_num]
            text_content += page.extract_text() + "\n\n"
        
        return text_content.strip()
    
    except Exception as e:
        st.error(f"Error extracting text from PDF: {e}")
        return None

def chunk_text(text, chunk_size=5000):
    """
    Split large text into smaller chunks for processing.
    
    Args:
        text: The text to chunk
        chunk_size: Maximum size of each chunk
        
    Returns:
        list: List of text chunks
    """
    words = text.split()
    chunks = []
    current_chunk = []
    current_size = 0
    
    for word in words:
        word_size = len(word) + 1  # +1 for space
        if current_size + word_size > chunk_size and current_chunk:
            chunks.append(' '.join(current_chunk))
            current_chunk = [word]
            current_size = word_size
        else:
            current_chunk.append(word)
            current_size += word_size
    
    if current_chunk:
        chunks.append(' '.join(current_chunk))
    
    return chunks

def get_pdf_metadata(pdf_file):
    """
    Extract metadata from PDF file.
    
    Args:
        pdf_file: Streamlit UploadedFile object
        
    Returns:
        dict: PDF metadata
    """
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        metadata = {
            'pages': len(pdf_reader.pages),
            'title': pdf_reader.metadata.get('/Title', 'Unknown') if pdf_reader.metadata else 'Unknown',
            'author': pdf_reader.metadata.get('/Author', 'Unknown') if pdf_reader.metadata else 'Unknown',
        }
        return metadata
    except Exception as e:
        return {'pages': 0, 'title': 'Unknown', 'author': 'Unknown', 'error': str(e)}
