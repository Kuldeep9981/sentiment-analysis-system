[README-frontend.md](https://github.com/user-attachments/files/35662312/README-frontend.md)
# Sentiment Analysis System

An interactive web application that analyzes text and predicts whether
the sentiment is **Positive** or **Negative**. The frontend is built
with Streamlit and sends review text to a FastAPI REST API for
prediction.

## Live Demo

-   **Streamlit App:** [Replace this with your deployed Streamlit URL](https://sentiment-analysis-systemv7imdb98.streamlit.app/).

## Features

-   Simple interface for entering text and getting a sentiment
    prediction
-   Positive and negative prediction results
-   Example reviews to try
-   API-powered predictions using a deployed FastAPI backend

## Architecture

``` text
User Input
   |
   v
Streamlit Frontend
   |
   v
FastAPI REST API
   |
   v
Text Preprocessing
   |
   v
TF-IDF Vectorization
   |
   v
Logistic Regression Model
   |
   v
Positive / Negative Prediction
```

## Tech Stack

-   Python
-   Streamlit
-   Requests
-   FastAPI (prediction backend)
-   Scikit-learn
-   TF-IDF
-   Logistic Regression
-   NLTK

## Run Locally

1.  Clone this repository:

    ``` bash
    git clone <your-frontend-repository-url>
    cd <repository-folder>
    ```

2.  Install dependencies:

    ``` bash
    pip install -r requirements.txt
    ```

3.  Start the Streamlit app:

    ``` bash
    streamlit run app.py
    ```

## Backend API

The frontend communicates with the deployed API:

-   **API Base URL:**
    https://imdb-sentiment-analysis-api-wkuk.onrender.com
-   **Prediction endpoint:** `/predict`
-   **Method:** `POST`

## Model

The backend uses a machine-learning pipeline based on TF-IDF text
features and Logistic Regression to classify text sentiment as Positive
or Negative.

## Repository Contents

-   `app.py` --- Streamlit application
-   `requirements.txt` --- Python dependencies

## Notes

This repository contains the frontend application. Model training,
preprocessing, and prediction are handled by the separate backend API
repository.
