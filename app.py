from flask import Flask, send_file, request, jsonify
import speech_recognition as sr
from difflib import SequenceMatcher

app = Flask(__name__)

@app.route("/")
def home():
    return send_file("index.html")

def get_accuracy(original, spoken):
    return round(SequenceMatcher(None, original.lower(), spoken.lower()).ratio() * 100, 2)

@app.route("/predict", methods=["POST"])
def predict():
    text_expected = request.form.get("expected")

    if "audio" not in request.files:
        return jsonify({"error": "No audio"}), 400

    audio = request.files["audio"]
    audio.save("speech.wav")

    rec = sr.Recognizer()
    try:
        with sr.AudioFile("speech.wav") as src:
            audio_data = rec.record(src)
            spoken_text = rec.recognize_google(audio_data)
    except:
        spoken_text = ""

    accuracy = get_accuracy(text_expected, spoken_text)

    return jsonify({
        "spoken": spoken_text,
        "expected": text_expected,
        "accuracy": accuracy
    })

if __name__ == "__main__":
    app.run(debug=True)
