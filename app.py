import streamlit as st
import os
from frame_extractor import extract_key_frames
from object_detection import detect_objects
from scene_summary import summarize_scene
from question_answering import answer_questions
import tempfile

st.set_page_config(page_title="GenAI Video Analyzer", layout="centered")

st.title("🎥 GenAI Video Analyzer")
st.write("Upload any video and get a scene summary and intelligent Q&A powered by AI.")

uploaded_file = st.file_uploader("📁 Upload a video", type=["mp4", "mov", "avi"])

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp:
        tmp.write(uploaded_file.read())
        temp_video_path = tmp.name

    st.video(temp_video_path)
    st.info("⏳ Processing video... please wait...")

    try:
        # Step 1: Extract Frames
        frames = extract_key_frames(temp_video_path)

        # Step 2: Object Detection
        detected = detect_objects(frames)

        # Step 3: Scene Summary
        summary = summarize_scene(detected)
        st.subheader("📝 Scene Summary")
        st.success(summary)

        # Step 4: Question Answering
        qa = answer_questions(summary)
        st.subheader("❓ Q&A Based on Video")
        st.info(qa)

    except Exception as e:
        st.error(f"⚠️ Something went wrong: {e}")
