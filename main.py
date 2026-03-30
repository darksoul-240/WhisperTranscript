import streamlit as st
from audio_trans import load_whisper_model, transcribe_audio
from datetime import datetime
import os
def main():
    st.title("Whisper Transcription App")
    st.markdown("""
    Upload your audio files (MP3, WAV, M4A, etc.) and get accurate transcriptions.
    **Optimized for Indian English** with high accuracy.
    """)
    uploaded_files=st.file_uploader("Upload your audio files", type=["mp3", "wav", "m4a", "flac", "mp4", "ogg"], accept_multiple_files=True, help="You can upload multiple files at once")

    if uploaded_files:
        st.success(f"{len(uploaded_files)} file(s) uploaded successfully!")
        model=load_whisper_model()
        if st.button("Transcribe All",type="primary"):
            st.header("transcriptions")
            for idx, audio_file in enumerate(uploaded_files,1):
                with st.expander(f"Transcription for {audio_file.name}", expanded=True):
                    with st.spinner(f"Transcribing {audio_file.name}..."):
                        transcription=transcribe_audio(audio_file, model, audio_file.name)
                        st.subheader("Transcription:")
                        st.write(transcription)
                        word_count = len(transcription.split())
                        char_count = len(transcription)

                        st.download_button(
                            label="Download Transcript",
                            data=transcription,
                            file_name=f"{os.path.splitext(audio_file.name)[0]}_transcription.txt",
                            mime="text/plain",
                            key=f"download_{idx}"
                        )

                        st.caption(f"Word Count: {word_count} | Character Count: {char_count}")
                        st.divider()
            st.success("All transcriptions completed!")
            if len(uploaded_files) > 1:
                if len(uploaded_files)>1:
                    all_trans=[]
                    for audio_file in uploaded_files:
                        transcription=transcribe_audio(audio_file,model, audio_file.name)
                        all_trans.append(f"\t\t\t\t\t---Transcription for {audio_file.name}---\n{transcription}\n\n\t\t\t\t\t-------------")
                        combined_text="\n".join(all_trans)
                        st.download_button(
                            label="Download All Transcriptions",
                            data=combined_text,
                            file_name=f"all_transcriptions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",mime="text/plain",type="secondary")

    with st.sidebar:
        st.header("About")
        st.markdown("""
        This app uses **Whisper AI** (medium model) for transcription.
        
        **Features:**
        - Multiple file upload
        - Separate transcriptions for each file
        - Download individual transcripts
        - High accuracy for Indian English
        
        **Supported formats:**
        MP3, WAV, M4A, FLAC, OGG
        """)
        st.header("Tips for Best Results")
        st.markdown("""
        - Clear audio = better results
        - Minimize background noise
        - First transcription takes longer (model loading)
        - Subsequent ones are faster!
        """)
        
if __name__=="__main__":
    main()


