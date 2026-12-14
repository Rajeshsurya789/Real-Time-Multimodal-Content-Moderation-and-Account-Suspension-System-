# BERT-Based Offensive Language Detection

A content-moderation application that classifies text as **Appropriate
(Safe)** or **Inappropriate (Offensive)** using a fine-tuned BERT
sequence-classification model. The web interface also accepts images,
extracts text from them using **EasyOCR**, and sends the extracted text
to the classifier.

## Features

-   Text-based offensive-language classification.
-   Image upload and text extraction using EasyOCR.
-   BERT-based binary classification.
-   Displays the extracted text, predicted class, and class
    probabilities.
-   Warning counter for content classified as potentially offensive.
-   Account-locking interface after the configured warning threshold is
    reached.
-   Confusion-matrix visualization for model evaluation.

## Application workflow

1.  The user enters text or uploads an image.
2.  For image input, EasyOCR extracts the visible text.
3.  The extracted or entered text is preprocessed.
4.  The processed text is tokenized and passed to the fine-tuned BERT
    model.
5.  The model returns class probabilities.
6.  The application displays the predicted category and probability
    scores.
7.  The moderation interface tracks warnings and applies the configured
    account restriction.

## Technology stack

-   **Python**
-   **Flask** -- web application and prediction routes
-   **Hugging Face Transformers** -- BERT tokenizer and
    sequence-classification model
-   **PyTorch** -- model inference
-   **EasyOCR** -- text extraction from uploaded images
-   **Pillow (PIL)** -- image handling
-   **NLTK** -- tokenization and stopword processing
-   **HTML, CSS and JavaScript** -- web interface

## Repository structure

``` text
project/
├── notebooks/                 # Model training and experiments
├── bert_model/                # Trained model files (store separately)
├── web/
│   ├── templates/              # HTML templates
│   ├── static/                 # CSS, JavaScript and interface assets
│   ├── uploads/                # Runtime uploads; do not commit user files
│   └── app.py                  # Flask application entry point
├── results/
│   ├── confusion_matrix_bert.png
│   ├── text_moderation_warning.png
│   ├── image_moderation_warning.png
│   ├── warning_threshold_reached.png
│   └── account_locked.png
├── requirements.txt
├── .gitignore
└── README.md
```

Adjust the structure above to match the final repository. Do not upload
large model weights, private user data, or temporary uploads directly to
GitHub.

## Model evaluation

The confusion matrix below was recorded for the BERT model. The matrix
uses class labels `0` and `1`; based on the application inference code,
class `0` represents **Appropriate** and class `1` represents
**Inappropriate**.

  Actual  Predicted      0 -- Appropriate   1 -- Inappropriate
  -------------------- ------------------ --------------------
  0 -- Appropriate                    741                   94
  1 -- Inappropriate                  120                4,002

-   Correct predictions: **4,743**
-   Total evaluated examples: **4,957**
-   Accuracy calculated from the displayed confusion matrix: **95.68%**

These figures describe the evaluation represented by this confusion
matrix. Add the dataset name, split, evaluation date, and other metrics
(precision, recall, F1-score) when those details are available. Do not
interpret this result as a guarantee of performance on new or real-world
content.

## Screenshots

Place the renamed screenshots in the `results/` directory. The following
filenames are suggested:

  -----------------------------------------------------------------------
  Suggested filename                  Screenshot
  ----------------------------------- -----------------------------------
  `text_moderation_warning.png`       Text prediction result with the
                                      first offensive-content warning

  `image_moderation_warning.png`      Image OCR and classification result
                                      with a warning

  `warning_threshold_reached.png`     Interface displaying the third
                                      warning

  `account_locked.png`                Account-locked notification after
                                      the warning threshold

  `confusion_matrix_bert.png`         BERT confusion matrix
  -----------------------------------------------------------------------

Embed them in this README using relative paths:

``` markdown
![Text moderation warning](results/text_moderation_warning.png)
![Image moderation warning](results/image_moderation_warning.png)
![Warning threshold reached](results/warning_threshold_reached.png)
![Account locked](results/account_locked.png)
![BERT confusion matrix](results/confusion_matrix_bert.png)
```

## Setup

### 1. Clone the repository

``` bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 2. Create and activate a virtual environment

``` bash
python -m venv venv
```

Windows:

``` bash
venv\Scripts\activate
```

macOS/Linux:

``` bash
source venv/bin/activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

The `requirements.txt` file should list the versions tested with this
project. PyTorch installation may need a platform-specific command; use
the official PyTorch installation selector if necessary.

### 4. Configure the model path

Set the model directory using a configurable environment variable rather
than a machine-specific absolute Windows path. For example:

``` python
import os

MODEL_DIR = os.getenv("MODEL_DIR", "bert_model")
```

Make sure the directory contains the trained model configuration,
weights, and tokenizer files required by the application. If the
tokenizer is loaded separately from `bert-base-uncased`, document that
choice and ensure it matches the preprocessing used during training.

### 5. Run the Flask application

Use the actual Flask entry-point filename in your project. For example:

``` bash
python app.py
```

Open the local address printed by Flask in your browser. For deployment,
use a production WSGI server such as Gunicorn or Waitress and disable
Flask debug mode.

## Important notes

-   This project is an academic/demo content-moderation system, not a
    definitive judge of intent or context.
-   Model predictions can be wrong, including for sarcasm, reclaimed
    language, quotations, slang, and OCR errors.
-   The warning and account-locking behavior is an application-level
    demonstration. Review the policy and implementation carefully before
    using it with real users.
-   Do not use the application to target, harass, or discriminate
    against people.
-   Do not commit API keys, credentials, private datasets, uploaded user
    images, or personal information.
-   The trained model files may be too large for a normal GitHub
    repository. Consider a model-hosting service or Git LFS, and check
    the applicable storage and bandwidth limits.

## Future improvements

-   Add authentication and role-based access.
-   Store warning counts safely in a database rather than process-local
    memory or an editable JSON file.
-   Add tests for preprocessing, text prediction, OCR, and warning
    thresholds.
-   Record precision, recall, F1-score, and per-class metrics alongside
    accuracy.
-   Improve handling of empty OCR results, unsupported images, and
    unusually large uploads.
-   Add deployment instructions for the selected hosting platform.

## Acknowledgements

Built with Python, Flask, PyTorch, Hugging Face Transformers, EasyOCR,
NLTK, and Pillow.
