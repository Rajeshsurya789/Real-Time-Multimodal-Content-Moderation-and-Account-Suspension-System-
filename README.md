# BERT-Based Offensive Language Detection

A content-moderation application that classifies text as **Appropriate
(Safe)** or **Inappropriate (Offensive)** using a fine-tuned BERT
sequence-classification model. The web interface also accepts images,
extracts text from them using **EasyOCR**, and sends the extracted text
to the classifier.

---
## Publication

- Real-Time Multimodal Content Moderation and Account Suspension System
- J. Rajesh surya, C. Kiran Mai and M. Gangappa
- Published in Proceedings of ICTBIG 2025, IEEE.
- IEEE Xplore: (https://ieeexplore.ieee.org/document/11323612)
- DOI: 10.1109/ICTBIG68706.2025.11323612

```
  title     = {Real-Time Multimodal Content Moderation and Account Suspension System },
  author    = { J. Rajesh surya, C. Kiran Mai and M. Gangappa },
  booktitle = {ICTBIG},
  year      = {2025},
  publisher = {IEEE},
  doi       = {10.1109/ICTBIG68706.2025.11323612}
}
```

## Results 

## confusion matrix
![Results](results/confusion_matrix_bert.png)


## image_moderation_warning1
![Results](results/image_moderation_warning1.png)


## image_moderation_warning2
![Results](results/image_moderation_warning1.png)


## warning_threshold_reached
![Results](results/warning_threshold_reached.png)


## account_locked
![Results](results/account_locked.png)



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
  `image_moderation_warning1.png`       result with the
                                      first offensive-content warning

  `image_moderation_warning2.png`      Image OCR and classification result
                                      with a warning

  `warning_threshold_reached.png`     Interface displaying the third
                                      warning

  `account_locked.png`                Account-locked notification after
                                      the warning threshold

  `confusion_matrix_bert.png`         BERT confusion matrix
  -----------------------------------------------------------------------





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
