def summarize_scene(detected_data):
    summary = []
    for frame_info in detected_data:
        summary.extend(frame_info["objects"])
    unique_objects = list(set(summary))
    
    return f"The video contains: {', '.join(unique_objects)}. There are approximately {len(detected_data)} key moments analyzed."
    