# Phishing Detection System

Classifies a URL as likely legitimate, suspicious or likely phishing.

## Method
- Data: PhiUSIIL Phishing URL dataset (UCI repository)
- Input: hostname only, with `www.` removed
- Model: character 2-4 gram TF-IDF + Logistic Regression
- Evaluation: 80/20 split with no site shared between train and test

## Results (test set, 42,046 hostnames)
| Metric | Value |
|---|---|
| Accuracy | 85.8% |
| Phishing precision | 83.4% |
| Phishing recall | 74.8% |

These are for the model alone, at a 0.5 cut-off, without the trusted list.

## Why not 99.8%?
An earlier version scored 99.8% but flagged wikipedia.org as phishing. In this
dataset all legitimate URLs are `https://www.<domain>` with no path, so the model
learned that format, and the app computed some features differently from the
dataset. Features such as URLSimilarityIndex (always 100 for legitimate rows)
also give the label away.

## Limitations
Misses about 1 in 4 phishing hostnames, can flag real sites, and does not inspect
the path or page content.

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Retrain
Download the dataset CSV, then: `python train.py PhiUSIIL_Phishing_URL_Dataset.csv`
