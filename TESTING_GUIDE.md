# 🧪 Testing Guide - AI Learning Platform

## Pre-Testing Checklist

Before you begin testing, ensure:
- ✅ Dependencies installed (`pip install -r requirements.txt`)
- ✅ Google AI API key obtained
- ✅ Test PDF files ready (various sizes and types)
- ✅ Microphone connected (for voice features)
- ✅ Speakers/headphones connected (for TTS)

## Test Scenarios

### 1. Initial Setup Test

**Objective**: Verify installation and basic functionality

**Steps**:
1. Run `streamlit run main_app.py`
2. Verify app opens in browser
3. Check sidebar displays correctly
4. Verify all UI elements load

**Expected Results**:
- ✅ App loads without errors
- ✅ Dashboard page displays
- ✅ API key input field visible
- ✅ Upload section visible

**Common Issues**:
- Module not found → Run `pip install -r requirements.txt`
- Port in use → Use `--server.port 8502`

---

### 2. API Key Test

**Objective**: Verify API key integration

**Steps**:
1. Enter invalid API key
2. Try to upload PDF
3. Enter valid API key
4. Upload PDF again

**Expected Results**:
- ✅ Invalid key shows error message
- ✅ Valid key accepted
- ✅ Features unlock after valid key

**Test Cases**:
- Empty key
- Invalid format key
- Valid key
- Key with spaces

---

### 3. PDF Upload Test

**Objective**: Test PDF processing functionality

**Test PDFs**:
- Small PDF (1-5 pages)
- Medium PDF (10-20 pages)
- Large PDF (50+ pages)
- PDF with images
- PDF with tables
- Scanned PDF (image-based)

**Steps** (for each PDF):
1. Click upload button
2. Select PDF file
3. Wait for processing
4. Check metadata display

**Expected Results**:
- ✅ Text-based PDFs process successfully
- ✅ Metadata displays correctly
- ✅ Page count accurate
- ⚠️ Scanned PDFs may fail (expected)

**Performance Benchmarks**:
- Small PDF: < 5 seconds
- Medium PDF: < 15 seconds
- Large PDF: < 30 seconds

---

### 4. Summary Generation Test

**Objective**: Test all summary types

**Test Cases**:

#### A. Detailed Summary
1. Navigate to Summary page
2. Select "Detailed Summary"
3. Choose "Intermediate" difficulty
4. Click "Generate Summary"

**Expected Results**:
- ✅ Summary generates in < 30 seconds
- ✅ Comprehensive coverage of content
- ✅ Well-structured output
- ✅ Appropriate difficulty level

#### B. Brief Overview
1. Select "Brief Overview"
2. Generate summary

**Expected Results**:
- ✅ 300-500 words
- ✅ Concise and clear
- ✅ Main points covered

#### C. Key Points
1. Select "Key Points"
2. Generate summary

**Expected Results**:
- ✅ Numbered list format
- ✅ 10-15 key points
- ✅ Brief explanations

**Difficulty Levels Test**:
- Test each difficulty: Beginner, Intermediate, Advanced, Expert
- Verify language complexity matches level

---

### 5. Quiz Generation Test

**Objective**: Test all quiz types and settings

**Test Matrix**:

| Quiz Type | Questions | Difficulty | Answers |
|-----------|-----------|------------|---------|
| Multiple Choice | 10 | Beginner | Yes |
| True/False | 15 | Intermediate | Yes |
| Short Answer | 20 | Advanced | No |
| Mixed Format | 25 | Expert | Yes |

**Steps** (for each combination):
1. Navigate to Quiz page
2. Select quiz type
3. Set number of questions
4. Choose difficulty
5. Toggle answer key
6. Generate quiz

**Expected Results**:
- ✅ Correct number of questions
- ✅ Appropriate difficulty
- ✅ Answers included/excluded as selected
- ✅ Clear formatting
- ✅ Questions relevant to PDF content

**Quality Checks**:
- Questions are clear and unambiguous
- Multiple choice has 4 options
- True/False are binary
- Short answer prompts are specific
- Answers are correct

---

### 6. Mind Map Test

**Objective**: Test mind map generation and visualization

**Steps**:
1. Navigate to Mind Map page
2. Click "Generate Mind Map"
3. Wait for generation
4. Interact with visualization

**Expected Results**:
- ✅ Mind map generates in < 45 seconds
- ✅ Main topic identified correctly
- ✅ 5-7 main branches
- ✅ 2-4 sub-concepts per branch
- ✅ Interactive Plotly chart displays
- ✅ Color-coded nodes
- ✅ Text outline available

**Interaction Tests**:
- Hover over nodes
- Zoom in/out
- Pan around
- View text structure

**Visual Quality**:
- No overlapping text
- Clear hierarchy
- Readable labels
- Aesthetic layout

---

### 7. Voice Q&A Test

**Objective**: Test audio recording and AI responses

**Prerequisites**:
- Microphone connected
- Browser permissions granted

**Steps**:
1. Navigate to Ask Questions page
2. Click microphone icon
3. Record question (5-10 seconds)
4. Stop recording
5. Click "Get Answer"
6. Wait for response

**Test Questions**:
- "What is the main topic of this document?"
- "Explain the first key concept in detail"
- "What are the most important points?"
- "Can you summarize chapter 2?"

**Expected Results**:
- ✅ Audio records successfully
- ✅ Question transcribed correctly
- ✅ Answer generated in < 20 seconds
- ✅ Answer relevant to PDF content
- ✅ Answer is 200-300 words
- ✅ Clear and comprehensive

**Edge Cases**:
- Very short question (< 2 seconds)
- Long question (> 30 seconds)
- Background noise
- Unclear speech

---

### 8. Text-to-Speech Test

**Objective**: Test TTS functionality

**Test Locations**:
- Summary page
- Quiz page
- Q&A answer

**Steps** (for each location):
1. Generate content
2. Click "🔊 Listen to Response"
3. Wait for audio generation
4. Play audio

**Expected Results**:
- ✅ Audio generates in < 10 seconds
- ✅ Audio plays correctly
- ✅ Voice is clear and natural
- ✅ Pronunciation accurate
- ✅ Appropriate pacing

**Quality Checks**:
- No robotic voice
- Proper pauses
- Correct emphasis
- Complete playback

---

### 9. Navigation Test

**Objective**: Test navigation and state management

**Steps**:
1. Upload PDF
2. Navigate to Summary → Generate
3. Navigate to Quiz → Generate
4. Navigate to Mind Map → Generate
5. Navigate to Questions → Ask question
6. Navigate back to Dashboard
7. Upload new PDF

**Expected Results**:
- ✅ All pages accessible
- ✅ Content persists when navigating
- ✅ New PDF resets state
- ✅ No crashes or errors
- ✅ Smooth transitions

**State Management**:
- Previous content cleared on new upload
- Session state maintained during navigation
- API key persists across pages

---

### 10. Error Handling Test

**Objective**: Test error scenarios

**Test Cases**:

#### A. No API Key
1. Don't enter API key
2. Try to use features

**Expected**: Error message displayed

#### B. Invalid PDF
1. Upload corrupted PDF
2. Upload image file as PDF

**Expected**: Error message, graceful failure

#### C. Network Issues
1. Disconnect internet
2. Try to generate content

**Expected**: Network error message

#### D. Large Content
1. Upload very large PDF (100+ pages)
2. Generate summary

**Expected**: May take longer or chunk content

#### E. API Quota Exceeded
1. Make many requests quickly

**Expected**: API error message

---

### 11. Performance Test

**Objective**: Measure performance metrics

**Metrics to Track**:

| Operation | Target Time | Acceptable |
|-----------|-------------|------------|
| App Load | < 3s | < 5s |
| PDF Upload (10 pages) | < 10s | < 20s |
| Summary Generation | < 30s | < 60s |
| Quiz Generation | < 30s | < 60s |
| Mind Map Generation | < 45s | < 90s |
| Voice Answer | < 20s | < 40s |
| TTS Generation | < 10s | < 20s |

**Load Test**:
- Upload 5 different PDFs sequentially
- Generate all features for each
- Monitor memory usage
- Check for memory leaks

---

### 12. Browser Compatibility Test

**Browsers to Test**:
- ✅ Google Chrome (latest)
- ✅ Microsoft Edge (latest)
- ✅ Firefox (latest)
- ✅ Safari (latest, macOS only)

**Features to Verify**:
- UI rendering
- Audio recording
- Audio playback
- File upload
- Interactive charts

---

### 13. Accessibility Test

**Objective**: Verify accessibility features

**Tests**:
- Keyboard navigation
- Screen reader compatibility
- Text-to-speech functionality
- High contrast mode
- Font size adjustments

---

## Bug Reporting Template

When you find a bug, report it with:

```markdown
**Bug Title**: Brief description

**Steps to Reproduce**:
1. Step 1
2. Step 2
3. Step 3

**Expected Behavior**: What should happen

**Actual Behavior**: What actually happened

**Environment**:
- OS: Windows/macOS/Linux
- Browser: Chrome/Firefox/etc.
- Python Version: 3.x
- App Version: 2.0

**Screenshots**: (if applicable)

**Error Messages**: (if any)
```

---

## Test Results Template

```markdown
## Test Session: [Date]

**Tester**: [Name]
**Environment**: [OS, Browser, Python version]
**PDF Used**: [Description]

### Results

| Test | Status | Notes |
|------|--------|-------|
| Setup | ✅ Pass | |
| API Key | ✅ Pass | |
| PDF Upload | ✅ Pass | |
| Summary | ⚠️ Warning | Slow on large PDFs |
| Quiz | ✅ Pass | |
| Mind Map | ❌ Fail | See bug #123 |
| Voice Q&A | ✅ Pass | |
| TTS | ✅ Pass | |
| Navigation | ✅ Pass | |

### Issues Found
1. [Issue description]
2. [Issue description]

### Recommendations
1. [Recommendation]
2. [Recommendation]
```

---

## Automated Testing (Future)

### Unit Tests (To Implement)
```python
# test_pdf_processor.py
def test_extract_text():
    # Test PDF text extraction
    pass

def test_chunk_text():
    # Test text chunking
    pass

# test_mindmap_generator.py
def test_generate_mindmap_data():
    # Test mind map data generation
    pass

# test_text_to_speech.py
def test_text_to_speech():
    # Test TTS generation
    pass
```

### Integration Tests (To Implement)
- End-to-end workflow tests
- API integration tests
- Database tests (if added)

---

## Performance Benchmarks

### Target Metrics
- **App Startup**: < 3 seconds
- **PDF Processing**: < 2 seconds per page
- **AI Response**: < 30 seconds
- **Mind Map**: < 45 seconds
- **TTS**: < 10 seconds

### Memory Usage
- **Idle**: < 200 MB
- **With PDF**: < 500 MB
- **After 10 operations**: < 800 MB

---

## Security Testing

### Tests to Perform
- ✅ API key not exposed in logs
- ✅ API key not in browser storage
- ✅ No XSS vulnerabilities
- ✅ File upload validation
- ✅ No sensitive data in URLs

---

## Regression Testing

After any code changes, re-test:
1. PDF upload and processing
2. All summary types
3. All quiz types
4. Mind map generation
5. Voice Q&A
6. Text-to-speech

---

## User Acceptance Testing

### Criteria for Success
- ✅ All features work as documented
- ✅ No critical bugs
- ✅ Performance acceptable
- ✅ UI intuitive
- ✅ Documentation accurate

### User Feedback Questions
1. Was the app easy to install?
2. Were features easy to find?
3. Did features work as expected?
4. Was the output quality good?
5. Would you use this regularly?

---

## Testing Checklist

### Before Release
- [ ] All test scenarios passed
- [ ] No critical bugs
- [ ] Performance benchmarks met
- [ ] Browser compatibility verified
- [ ] Documentation accurate
- [ ] Error handling tested
- [ ] Security checks passed
- [ ] User acceptance testing completed

### After Release
- [ ] Monitor error logs
- [ ] Collect user feedback
- [ ] Track performance metrics
- [ ] Address reported issues

---

**Happy Testing!** 🧪
