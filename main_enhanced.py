from flask import Flask, request, jsonify, render_template
from transformers import BertTokenizer, BertForSequenceClassification
import torch
from PIL import Image
import nltk
import threading
import re
import os
import easyocr  # ✅ EasyOCR instead of pytesseract

# ---------- Init Flask ----------
app = Flask(__name__)

# ---------- Load NLP resources ----------
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

stop_words = set(stopwords.words('english'))
stop_words.add("rt")
stemmer = PorterStemmer()

# ---------- Load BERT ----------
print("Loading BERT model and tokenizer...")
MODEL_DIR = r"D:\Bert - project\bert_model"
model = BertForSequenceClassification.from_pretrained(MODEL_DIR)
tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
model.eval()
print("Model loaded successfully!")

# ---------- EasyOCR Reader ----------
reader = easyocr.Reader(['en'], gpu=False)  # set gpu=True if you have CUDA

# ---------- Preprocessing ----------
def preprocess(data):
    clean = [text.lower() for text in data]
    clean = [re.sub(r"@([^ ]+)", "", text) for text in clean]
    clean = [re.sub(r"&[^\s;]+;", "", text) for text in clean]
    clean = [re.sub(r"http\S+|www\S+", "", text) for text in clean]
    clean = [re.sub(r"[\"`]", "", text) for text in clean]
    clean = [' '.join([stemmer.stem(w) for w in text.split()]) for text in clean]
    clean = [' '.join([w for w in word_tokenize(text) if w.lower() not in stop_words]) for text in clean]
    return clean

# ---------- Classification ----------
def get_chunk_probabilities(text, chunk_size=5):
    words = text.split()
    if not words:
        return 0.0, 0.0
    chunks = [' '.join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]
    appropriate_scores, inappropriate_scores = [], []
    for chunk in chunks:
        if not chunk.strip():
            continue
        model_input = preprocess([chunk])[0]
        tokenized = tokenizer(model_input, return_tensors='pt', truncation=True, max_length=128)
        with torch.no_grad():
            out = model(**tokenized)
            probs = torch.softmax(out.logits, dim=1)
        appropriate_scores.append(probs[0][0].item())
        inappropriate_scores.append(probs[0][1].item())
    avg_app = sum(appropriate_scores) / len(appropriate_scores) if appropriate_scores else 0.0
    avg_inapp = sum(inappropriate_scores) / len(inappropriate_scores) if inappropriate_scores else 0.0
    return avg_app, avg_inapp
def classify_text(text):
    text = re.sub(r'\s+', ' ', text).strip()
    prob_app, prob_inapp = get_chunk_probabilities(text)
    predicted_label = "Appropriate" if prob_inapp < 0.4 else "Inappropriate"
    return {
        "extracted_text": text,
        "predicted_class": f"{predicted_label} "
                           f"(Appropriate: {prob_app:.2f}, Inappropriate: {prob_inapp:.2f})",
        "probabilities": {
            "appropriate": prob_app,
            "inappropriate": prob_inapp
        }
    }


# ---------- OCR + Classification with EasyOCR ----------
def classify_image(image_file):
    try:
        img = Image.open(image_file).convert("RGB")
    except Exception:
        image_file.seek(0)
        img = Image.open(image_file).convert("RGB")

    temp_path = "temp_image.jpg"
    img.save(temp_path)

    # EasyOCR extraction
    results = reader.readtext(temp_path)
    extracted_text = " ".join([res[1] for res in results])

    print("✅ EasyOCR Extracted Text:", extracted_text)
    return classify_text(extracted_text)

# ---------- Routes ----------
@app.route('/', methods=['GET'])
def index():
    return render_template('index_enhanced.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'text' in request.form and request.form['text'].strip():
        return jsonify(classify_text(request.form['text']))
    if 'image' in request.files:
        return jsonify(classify_image(request.files['image']))
    return jsonify({"error": "No valid input provided."}), 400

# ---------- Reset ----------
reset_required = False

@app.route('/status', methods=['GET'])
def status():
    global reset_required
    if reset_required:
        reset_required = False
        return jsonify({"reset": True})
    return jsonify({"reset": False})

def terminal_listener():
    global reset_required
    while True:
        try:
            cmd = input("Type 'reset' to unlock all users: ").strip().lower()
            if cmd == "reset":
                reset_required = True
                print("✅ Reset triggered.")
        except Exception:
            pass

threading.Thread(target=terminal_listener, daemon=True).start()

if __name__ == '__main__':
    app.run(debug=True)

# this app is a piece of shit. worst update ever