from frame_extractor import extract_key_frames
from object_detection import detect_objects
from scene_summary import summarize_scene
from question_answering import answer_questions

VIDEO_PATH = "sample_video.mp4"

print("🔹 Extracting key frames...")
frames = extract_key_frames(VIDEO_PATH)

print("🔹 Detecting objects in frames...")
detected_data = detect_objects(frames)

print("🔹 Summarizing scene...")
scene_description = summarize_scene(detected_data)

print("🔹 Scene Summary:\n", scene_description)

print("🔹 Generating Q&A based on scene...")
qa_output = answer_questions(scene_description)

print("🔹 Final Output:")
print(qa_output)
