import os
import uuid
from deepface import DeepFace
from flask import Flask, render_template, request, redirect, url_for
from PIL import Image
import sqlite3

app = Flask(__name__)
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'static/uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}


def allowed_file(filename):
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def log_analysis(emotion):
    """Logs the dominant emotion to the database."""
    DB_NAME = 'database.db'
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO analysis_log (dominant_emotion, timestamp) 
            VALUES (?, datetime('now'))
        ''', (emotion,))
        conn.commit()
        conn.close()
    except sqlite3.Error as e:
        print(f"Database logging error: {e}")


def analyze_emotion(img_path):
    try:
        result = DeepFace.analyze(
            img_path=img_path,
            actions=["emotion"],
            enforce_detection=False
        )

        if not result:
            return {"error": "No face detected in the image."}

        main_result = result[0]

        dominant_class = f"emotion-text-color-{main_result['dominant_emotion'].lower()}"

        emotion_data = {
            "dominant_emotion": main_result['dominant_emotion'].upper(),
            "dominant_class": dominant_class,
            "scores": {k.capitalize(): f"{v:.2f}%" for k, v in main_result['emotion'].items()},
            "region": main_result['region']
        }
        return emotion_data

    except Exception as e:
        print(f"Analysis Error: {e}")
        return {"error": f"An unexpected error occurred during analysis: {e}"}


@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template('index.html', error='No file part')

        file = request.files['file']

        if file.filename == '':
            return render_template('index.html', error='No selected file')

        if file and allowed_file(file.filename):
            filename = str(uuid.uuid4()) + '.' + file.filename.rsplit('.', 1)[1].lower()
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            img_pil = Image.open(filepath)
            img_width, img_height = img_pil.size

            analysis_results = analyze_emotion(filepath)

            if "error" in analysis_results:
                os.remove(filepath)
                return render_template('index.html', error=analysis_results['error'])

            # Log successful analysis to the database
            log_analysis(analysis_results['dominant_emotion'])

            return render_template('index.html',
                                   results=analysis_results,
                                   filename=filename,
                                   img_width=img_width,
                                   img_height=img_height)

    return render_template('index.html')


if __name__ == '__main__':
    print("Application ready to run via Gunicorn or locally.")