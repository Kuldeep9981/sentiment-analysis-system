[README.md](https://github.com/user-attachments/files/35785638/README.md)
# Sentiment Analysis System

An end-to-end NLP project that classifies movie reviews as **positive** or **negative**. It covers text preprocessing, a comparison of vectorizers and classifiers, and deployment as a REST API (FastAPI) with an interactive web app (Streamlit).

**Final model:** TF-IDF + Logistic Regression, about **89.91% accuracy** on a held-out test set of 10,000 reviews.

## Live Demo

| Component | Link |
|---|---|
| Streamlit app | ![Streamlit app screenshot](streamlit_app.png)
| API base URL | https://imdb-sentiment-analysis-api-wkuk.onrender.com |
| API docs (Swagger) | https://imdb-sentiment-analysis-api-wkuk.onrender.com/docs |

> The API runs on a free Render instance, so the first request after a period of inactivity can take up to a minute while the service wakes up.

## Screenshot

`<ADD A SCREENSHOT OR GIF OF THE STREAMLIT APP HERE>`

## Project Overview

- **Dataset:** IMDB movie reviews, 50,000 labelled reviews (25,000 positive, 25,000 negative)
- **Task:** binary sentiment classification
- **Split:** 80% train (40,000) / 20% test (10,000)
- **Approach:** clean the text, vectorize it, compare several models with tuning, deploy the best one

## Architecture

```text
User enters a review
        |
        v
Streamlit frontend (Streamlit Community Cloud)
        |   HTTP POST /predict (JSON)
        v
FastAPI backend (Render)
        |
        v
Text preprocessing  ->  TF-IDF vectorizer  ->  Logistic Regression
        |
        v
Prediction: positive / negative
```

## Text Preprocessing

| Step | Example |
|---|---|
| HTML tag removal | `<br />Good movie` -> `Good movie` |
| Lowercasing | `AMAZING Movie` -> `amazing movie` |
| URL removal | `Visit www.example.com` -> `Visit` |
| Punctuation removal | `Great!!!` -> `Great` |
| Emoji handling | converted to text with the `emoji` library (`demojize`) |
| Contraction / chat-word expansion | `dont` -> `do not`, `wont` -> `will not` (custom mapping) |
| Stopword removal (NLTK) | `This is a good movie` -> `good movie` |
| Tokenization | `good movie` -> `['good', 'movie']` |

**Negation handling:** apostrophes are removed first (`don't` -> `dont`), then contractions are expanded to `do not`, and negation words such as `not`, `no`, `never` and `nor` are excluded from the stopword list, so phrases like "not good" keep their meaning. A spelling-correction step (TextBlob) was tested but not applied because it is too slow for 50,000 reviews.

## Experiments and Results

Two vectorizers (Bag of Words and TF-IDF, both with `max_features=10000`) were compared across four classifiers. Vectorizers were fitted on the training data only to avoid data leakage, and hyperparameters were tuned with 5-fold `GridSearchCV` on the training set.

| Algorithm | Vectorizer | Test accuracy | After tuning |
|---|---|---|---|
| **Logistic Regression** | **TF-IDF** | **89.91%** | 89.91% (best `C=1`) |
| Logistic Regression | Bag of Words | 87.76% | 89.16% |
| Linear SVM | TF-IDF | 88.92% | 89.77% |
| Linear SVM | Bag of Words | 84.67% | not tuned |
| Multinomial Naive Bayes | TF-IDF | 85.99% | not tuned |
| Multinomial Naive Bayes | Bag of Words | 85.50% | not tuned |
| Random Forest (50 trees) | TF-IDF | 85.18% | not tuned |

**Selected model:** TF-IDF + Logistic Regression. Its 5-fold cross-validation accuracy was 89.38%, close to the 89.91% test accuracy, which suggests the model is not overfitting. It misclassified 1,009 of 10,000 test reviews.

### Detailed metrics (final model)

| Class | Precision | Recall | F1-score | Support |
|---|---|---|---|---|
| Negative | 0.91 | 0.88 | 0.90 | 4,961 |
| Positive | 0.89 | 0.91 | 0.90 | 5,039 |

`<ADD THE CONFUSION MATRIX IMAGE FROM YOUR NOTEBOOK>`

### Error analysis

`<ADD 3-5 EXAMPLES OF MISCLASSIFIED REVIEWS AND WHY THEY FAILED, e.g. sarcasm, mixed opinions>`

## API Usage

### Endpoint

`POST /predict`

### Request

```json
{
  "review": "The movie was fantastic. I really enjoyed it!"
}
```

### Response

```json
{
  "review": "The movie was fantastic. I really enjoyed it!",
  "prediction": "positive"
}
```

### Python example

```python
import requests

url = "https://imdb-sentiment-analysis-api-wkuk.onrender.com/predict"
payload = {"review": "The movie was fantastic. I really enjoyed it!"}

response = requests.post(url, json=payload)
print(response.status_code)
print(response.json())
```

## Tech Stack

- **Language:** Python
- **NLP and ML:** NLTK, Scikit-learn (TF-IDF, Logistic Regression, Naive Bayes, Random Forest)
- **Backend:** FastAPI, Uvicorn
- **Frontend:** Streamlit, Requests
- **Deployment:** Render (API), Streamlit Community Cloud (app)
- **Model storage:** Pickle

## Repositories

| Repository | Purpose |
|---|---|
| Backend: `<ADD URL>` | FastAPI app, preprocessing, saved model and vectorizer |
| Frontend: `<ADD URL>` | Streamlit app |
| Notebook: `<ADD URL OR PATH>` | Data cleaning, experiments and model training |

## Run Locally

### Backend

```bash
git clone <your-backend-repository-url>
cd <backend-folder>

python -m venv venv
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# macOS / Linux:
# source venv/bin/activate

python -m pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://127.0.0.1:8000/docs to try the API.

### Frontend

```bash
git clone <your-frontend-repository-url>
cd <frontend-folder>

pip install -r requirements.txt
streamlit run app.py
```

To use a local backend, change the API URL in `app.py` to `http://127.0.0.1:8000/predict`.

## Backend Repository Contents

- `app.py`: FastAPI routes and prediction logic
- `preprocess.py`: text preprocessing (must match the preprocessing used during training)
- `requirements.txt`: dependencies
- `sentiment_model1.pkl`: trained Logistic Regression model
- `tfidf_vectorizerr.pkl`: fitted TF-IDF vectorizer

## Limitations

- The model was trained on movie reviews, so performance on other domains (product reviews, social media, news) has not been validated.
- Bag-of-words style features cannot reliably capture sarcasm, irony or long-range context.
- Predictions are model outputs and can be wrong.

## Future Improvements

- Add n-grams (1, 2) and hyperparameter tuning with cross-validation
- Return a confidence score with each prediction
- Add model explainability (top positive and negative words)
- Compare against a transformer model such as DistilBERT
- Add a `/health` endpoint, tests and a Dockerfile

## Author

**Kuldeep Patidar**
`<ADD LINKEDIN / GITHUB / EMAIL>`

## License

`<ADD A LICENSE, e.g. MIT, and include a LICENSE file>`
