from deepface import DeepFace

print("Loading emotion detection model...")

model = DeepFace.build_model("Emotion")

model.save("face_emotionModel.h5")

print("Model has been successfully saved as face_emotionModel.h5 ✅")