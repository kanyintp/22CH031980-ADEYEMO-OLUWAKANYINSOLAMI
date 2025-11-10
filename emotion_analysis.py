from deepface import DeepFace
import os

img_path = r"C:\Users\Dexter\PycharmProjects\pythonProject1\sample_img.jpg"

# --- Analysis ---
print(f"Analyzing emotion for image: {img_path}")

try:
    # DeepFace will automatically load face_emotionModel.h5 from the current directory.

    result = DeepFace.analyze(
        img_path=img_path,
        actions=["emotion"],
        # Set to False to bypass the strict face detection check,
        # allowing the script to proceed even if the face detection is low confidence.
        enforce_detection=False
    )

    # Display the results
    if result:
        print("\n--- Analysis Result ---")
        # Assuming only one face is detected, access the first element
        main_result = result[0]
        print(f"Dominant Emotion: **{main_result['dominant_emotion'].upper()}**")
        print("Emotion Scores:")
        for emotion, score in main_result['emotion'].items():
            print(f"  - {emotion.capitalize()}: {score:.2f}%")
        print(f"Region: {main_result['region']}")
    else:
        print("No face detected in the image.")

except Exception as e:
    print(f"An error occurred during analysis: {e}")