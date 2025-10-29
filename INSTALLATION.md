# 💻 Installation & Setup Guide

## System Requirements

### Minimum Requirements
- **OS**: Windows 10/11, macOS 10.14+, or Linux
- **Python**: 3.8 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Storage**: 500MB free space
- **Internet**: Required for AI features

### Software Prerequisites
- Python 3.8+ ([Download](https://www.python.org/downloads/))
- pip (included with Python)
- Web browser (Chrome, Firefox, Edge, or Safari)

## Installation Methods

### Method 1: Automated Setup (Windows - Recommended)

**Step 1**: Download or clone the repository
```bash
git clone <repository-url>
cd ai-python-tutor
```

**Step 2**: Run the setup script
```bash
setup.bat
```

This will:
- Create a virtual environment
- Install all dependencies
- Verify installation

**Step 3**: Run the application
```bash
run.bat
```

### Method 2: Manual Setup (All Platforms)

**Step 1**: Clone the repository
```bash
git clone <repository-url>
cd ai-python-tutor
```

**Step 2**: Create virtual environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

**Step 3**: Install dependencies
```bash
pip install -r requirements.txt
```

**Step 4**: Run the application
```bash
streamlit run main_app.py
```

### Method 3: Direct Installation (No Virtual Environment)

**Not recommended, but possible:**

```bash
pip install -r requirements.txt
streamlit run main_app.py
```

## Dependency Installation Details

### Core Dependencies
```bash
pip install streamlit                # Web framework
pip install google-generativeai      # Gemini AI
pip install streamlit-extras         # UI components
```

### PDF Processing
```bash
pip install PyPDF2                   # PDF text extraction
```

### Visualization
```bash
pip install plotly                   # Mind map charts
```

### Audio Features
```bash
pip install gtts                     # Text-to-speech
pip install pydub                    # Audio processing
```

## Getting Your API Key

### Step-by-Step Guide

1. **Visit Google AI Studio**
   - Go to: https://aistudio.google.com/app/apikey

2. **Sign In**
   - Use your Google account
   - Accept terms of service

3. **Create API Key**
   - Click "Create API key"
   - Choose "Create API key in new project"
   - Copy the generated key

4. **Save Your Key**
   - Store it securely
   - Don't share it publicly
   - Don't commit it to version control

5. **Use in Application**
   - Paste in sidebar when app starts
   - Key is stored in session only

### API Key Best Practices
- ✅ Keep it private
- ✅ Use environment variables for production
- ✅ Regenerate if compromised
- ✅ Monitor usage in Google AI Studio
- ❌ Don't hardcode in files
- ❌ Don't share in screenshots
- ❌ Don't commit to Git

## Verification Steps

### 1. Check Python Version
```bash
python --version
# Should show 3.8 or higher
```

### 2. Check pip Installation
```bash
pip --version
# Should show pip version
```

### 3. Verify Dependencies
```bash
pip list
# Should show all required packages
```

### 4. Test Streamlit
```bash
streamlit --version
# Should show Streamlit version
```

### 5. Run Application
```bash
streamlit run main_app.py
# Should open browser at localhost:8501
```

## Troubleshooting

### Issue: "Python not found"
**Solution**:
- Install Python from python.org
- Add Python to PATH during installation
- Restart terminal after installation

### Issue: "pip not found"
**Solution**:
```bash
python -m ensurepip --upgrade
```

### Issue: "Module not found" errors
**Solution**:
```bash
pip install -r requirements.txt --upgrade
```

### Issue: "Permission denied"
**Solution**:
```bash
# Windows: Run as Administrator
# macOS/Linux: Use sudo
sudo pip install -r requirements.txt
```

### Issue: "Port already in use"
**Solution**:
```bash
# Use different port
streamlit run main_app.py --server.port 8502
```

### Issue: "API Key invalid"
**Solution**:
- Verify key is copied correctly
- Check for extra spaces
- Generate new key if needed
- Ensure API is enabled in Google Cloud

### Issue: "PDF not processing"
**Solution**:
- Ensure PDF contains text (not just images)
- Try a different PDF
- Check file isn't corrupted
- Verify file size is reasonable (<50MB)

### Issue: "Audio not working"
**Solution**:
- Check browser microphone permissions
- Ensure microphone is connected
- Try different browser
- Check system audio settings

## Platform-Specific Notes

### Windows
- Use `setup.bat` and `run.bat` for easy setup
- May need to enable script execution:
  ```powershell
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  ```

### macOS
- May need to install Xcode Command Line Tools:
  ```bash
  xcode-select --install
  ```
- Use `python3` instead of `python`

### Linux
- May need to install additional packages:
  ```bash
  sudo apt-get update
  sudo apt-get install python3-pip python3-venv
  ```

## Environment Variables (Optional)

For production deployment, use environment variables:

```bash
# Create .env file
GOOGLE_API_KEY=your_api_key_here

# Load in application
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv('GOOGLE_API_KEY')
```

Install python-dotenv:
```bash
pip install python-dotenv
```

## Updating the Application

### Update Dependencies
```bash
pip install -r requirements.txt --upgrade
```

### Update from Git
```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

## Uninstallation

### Remove Virtual Environment
```bash
# Windows
rmdir /s .venv

# macOS/Linux
rm -rf .venv
```

### Remove Dependencies
```bash
pip uninstall -r requirements.txt -y
```

## Performance Optimization

### For Faster Loading
- Use SSD storage
- Ensure good internet connection
- Close unnecessary applications
- Use latest Python version

### For Better AI Responses
- Use clear, well-formatted PDFs
- Limit PDF size to <50 pages for best results
- Ensure stable internet connection
- Use specific questions for Q&A

## Security Checklist

- ✅ API key not hardcoded
- ✅ .env file in .gitignore
- ✅ Virtual environment used
- ✅ Dependencies up to date
- ✅ HTTPS used for API calls
- ✅ No sensitive data in logs

## Next Steps

After successful installation:

1. ✅ Read `QUICKSTART.md` for quick start
2. ✅ Read `README_NEW.md` for full documentation
3. ✅ Check `FEATURES.md` for feature list
4. ✅ Upload a test PDF
5. ✅ Explore all features

## Support

If you encounter issues:

1. Check this installation guide
2. Review `QUICKSTART.md`
3. Check troubleshooting section
4. Review error messages carefully
5. Open an issue on GitHub

## Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Google AI Documentation](https://ai.google.dev/)
- [Python Documentation](https://docs.python.org/)
- [PyPDF2 Documentation](https://pypdf2.readthedocs.io/)

---

**Installation Complete!** 🎉  
Ready to start learning with AI! 🚀
