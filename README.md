# 🌾 Crop Recommendation System

A machine-learning-powered Streamlit web app that recommends the best crop to cultivate based on soil nutrients and climate conditions.

## 📌 Project Overview

Given soil parameters and climatic data, this app predicts the most suitable crop from **22 possible crops** using a **Random Forest Classifier**.

## 🔧 Features

- **Interactive sliders** for all input parameters
- **Real-time prediction** with confidence score
- **Top-5 crop probability chart**
- **Dataset EDA** — preview, statistics, and feature distribution

## 📥 Input Parameters

| Parameter | Description | Unit |
|-----------|-------------|------|
| N | Nitrogen content in soil | ratio |
| P | Phosphorus content in soil | ratio |
| K | Potassium content in soil | ratio |
| Temperature | Ambient temperature | °C |
| Humidity | Relative humidity | % |
| pH | Soil pH value | — |
| Rainfall | Annual rainfall | mm |

## 🌱 Supported Crops (22)

Rice, Maize, Chickpea, KidneyBeans, PigeonPeas, MothBeans, MungBean, Blackgram, Lentil, Pomegranate, Banana, Mango, Grapes, Watermelon, Muskmelon, Apple, Orange, Papaya, CoconutTree, Cotton, Jute, Coffee

## 🚀 Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/<your-username>/crop-recommendation.git
cd crop-recommendation

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the app
streamlit run app.py
```

## ☁️ Deploy on Streamlit Cloud

1. Push this repo to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app**.
3. Select your repo, branch (`main`), and set **Main file path** to `app.py`.
4. Click **Deploy** — done! 🎉

## 📁 Project Structure

```
crop-recommendation/
├── app.py                      # Streamlit application
├── model.pkl                   # Trained Random Forest model
├── Crop_recommendation.csv     # Dataset
├── requirements.txt            # Python dependencies
├── .gitignore
└── README.md
```

## 🤖 Model

- **Algorithm:** Random Forest Classifier
- **Library:** scikit-learn
- **Training data:** Crop_recommendation dataset (2200 samples, 22 classes)

## 👥 Group 2
