# 🎙️ Audio Transcription Web App

A simple, powerful web app for transcribing audio files using Whisper AI. Optimized for Indian English with high accuracy.

##  Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- **streamlit**: Framework for building the web interface
- **faster-whisper**: Optimized Whisper implementation for transcription

### 2. Run the App

```bash
streamlit run audio_transcriber.py
```

The app will open automatically in your browser at `http://localhost:8501`

### 3. Use the App

1. **Upload Files**: Click "Browse files" and select one or more audio files
2. **Transcribe**: Click "🚀 Transcribe All Files"
3. **View Results**: Each file gets its own section with transcription
4. **Download**: Download individual transcriptions or all combined

## 📚 How It Works - Code Walkthrough

### The Main Components

#### 1. **Model Loading** (`load_whisper_model()`)
```python
@st.cache_resource
def load_whisper_model():
    model = WhisperModel("medium", device="cpu", compute_type="int8")
    return model
```
- `@st.cache_resource`: This is a Streamlit decorator that caches the model
  - The model only loads ONCE, not every time you interact with the app
  - Saves time and memory
- `"medium"`: We use the medium-sized model
  - Better accuracy for accents (including Indian English)
  - Good balance between speed and quality
- `device="cpu"`: Uses your laptop's CPU (not GPU)
- `compute_type="int8"`: Reduces memory usage without losing much accuracy

**Why this matters for you:**
- First transcription: Takes 10-20 seconds (model loading)
- Subsequent transcriptions: Much faster (2-5 seconds per file)

#### 2. **Transcription Function** (`transcribe_audio()`)
```python
def transcribe_audio(audio_file, model, filename):
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
        tmp_file.write(audio_file.read())
        tmp_path = tmp_file.name
    
    # Transcribe
    segments, info = model.transcribe(tmp_path, language="en", beam_size=5)
    transcription = " ".join([segment.text for segment in segments])
    
    # Cleanup
    os.unlink(tmp_path)
    return transcription
```

**What's happening:**
1. **Temporary File**: Streamlit gives us a file object, but Whisper needs a file path
   - We create a temporary file on disk
   - Write the uploaded audio to it
   - Give that path to Whisper
2. **Transcription**:
   - `language="en"`: Tells Whisper to expect English (improves accuracy)
   - `beam_size=5`: Higher = more accurate (but slower)
   - Whisper returns "segments" (chunks of transcribed text)
3. **Combining Segments**: We join all segments into one text
4. **Cleanup**: Delete the temporary file to save disk space

#### 3. **Batch Processing** (in `main()`)
```python
for idx, audio_file in enumerate(uploaded_files, 1):
    with st.expander(f"📄 {audio_file.name}", expanded=True):
        transcription = transcribe_audio(audio_file, model, audio_file.name)
        st.write(transcription)
        # Download button for THIS file
        st.download_button(
            data=transcription,
            file_name=f"{os.path.splitext(audio_file.name)[0]}_transcription.txt",
            key=f"download_{idx}"
        )
```

**What's happening:**
- `enumerate(uploaded_files, 1)`: Loop through files with index starting at 1
- Each file gets its own **expander** (collapsible section)
- Each transcription is stored and displayed separately
- Each download button has a unique `key` (required by Streamlit)
- `os.path.splitext()`: Removes the file extension (e.g., "audio.mp3" → "audio")

## 🎯 Key Learning Points

### 1. **Caching** (`@st.cache_resource`)
- Expensive operations (like loading models) should be cached
- Streamlit re-runs your entire script on every interaction
- Caching prevents re-loading the model every time

### 2. **File Handling**
- Web uploads give you file objects (in-memory)
- Some libraries need file paths (on-disk)
- Use `tempfile` to bridge the gap
- Always clean up temporary files!

### 3. **Batch Processing**
- Process multiple items in a loop
- Keep results separate (don't overwrite)
- Use unique identifiers (like `idx` in the key)

### 4. **User Experience**
- Show progress with `st.spinner()`
- Organize with expanders and columns
- Provide multiple download options

## 🔧 Customization Options

### Change Model Size
In `load_whisper_model()`, change `"medium"` to:
- `"small"`: Faster, less accurate (good for testing)
- `"large"`: Slower, more accurate (best quality)

```python
model = WhisperModel("large", device="cpu", compute_type="int8")
```

### Change Language
In `transcribe_audio()`, change `language="en"` to:
- `"hi"`: Hindi
- `"ta"`: Tamil
- `"te"`: Telugu
- Or remove it entirely for auto-detection

### Adjust Accuracy vs Speed
Change `beam_size`:
- `beam_size=1`: Fastest, least accurate
- `beam_size=5`: Balanced (default)
- `beam_size=10`: Slowest, most accurate

## 📊 Performance Expectations

On your laptop (i7-1255U, 16GB RAM):
- **First transcription**: 10-20 seconds (model loading)
- **Subsequent transcriptions**: 
  - 1 minute audio ≈ 5-10 seconds
  - 10 minute audio ≈ 30-60 seconds
- **Memory usage**: ~3-4GB while transcribing

## 🐛 Troubleshooting

### "Port 8501 is already in use"
```bash
streamlit run audio_transcriber.py --server.port 8502
```

### "Out of memory" error
Switch to smaller model:
```python
model = WhisperModel("small", device="cpu", compute_type="int8")
```

### Poor transcription quality
1. Check audio quality (clear speech, minimal background noise)
2. Try larger model (`"large"`)
3. Increase `beam_size` to 10

## 🎓 Next Steps to Learn More

1. **Add Features**:
   - Support for multiple languages
   - Speaker diarization (who said what)
   - Timestamp markers
   - Export to SRT (subtitle format)

2. **Improve Performance**:
   - Add GPU support (if you get a better machine)
   - Implement progress bars for long files
   - Cache transcriptions (don't re-transcribe same file)

3. **Deploy It**:
   - Learn Docker to containerize it
   - Deploy on Streamlit Cloud (free hosting)
   - Share with friends!

## 📝 Code Structure Summary

```
audio_transcriber.py
├── Imports
├── Page Configuration (st.set_page_config)
├── Model Loading (load_whisper_model)
├── Transcription Logic (transcribe_audio)
├── Main UI (main)
│   ├── Title & Description
│   ├── Sidebar Info
│   ├── File Uploader
│   ├── Batch Processing Loop
│   │   ├── Individual Transcriptions
│   │   └── Download Buttons
│   └── Combined Download Option
└── App Runner
```

