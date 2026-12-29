<<<<<<< HEAD
=======
# Smart-Traffic-Predictor
ML-based traffic prediction using XGBoost, FastAPI and Docker.
>>>>>>> 5fd60a6e651d963574dc005e684079711c837384
# 🚦 Smart Traffic & Congestion Predictor

An end-to-end Machine Learning project that predicts next-hour traffic volume using **XGBoost**, deployed as a REST API using **FastAPI** and containerized with **Docker**.

## 📌 Project Overview

Traffic congestion is a major challenge in urban transportation. This project uses historical traffic data and weather information to predict traffic volume for the next hour.

The model uses historical traffic patterns, weather conditions, and time-based features to generate traffic predictions.

## 🎯 Objectives

- Predict next-hour traffic volume using Machine Learning.
- Analyze the relationship between traffic patterns and weather conditions.
- Build a REST API for real-time prediction requests.
- Containerize the application using Docker.
- Create a reproducible and portable ML deployment workflow.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn, XGBoost |
| API Development | FastAPI, Pydantic |
| Model Serialization | Joblib, XGBoost JSON |
| Containerization | Docker |
| API Testing | Swagger UI |

## 📂 Dataset

**Metro Interstate Traffic Volume Dataset**

- Source: UCI Machine Learning Repository
- Contains historical hourly traffic observations.
- Includes traffic volume, temperature, rainfall, snowfall, cloud coverage, holiday information, and weather conditions.

## ⚙️ Machine Learning Workflow

1. Data collection and loading.
2. Data cleaning and preprocessing.
3. Exploratory Data Analysis (EDA).
4. Feature engineering:
   - Hour
   - Day of week
   - Month
   - Year
   - Weekend indicator
5. Categorical encoding and numerical scaling.
6. Model training and evaluation.
7. XGBoost model serialization.
8. FastAPI integration.
9. Docker containerization.

## 📊 Model Performance

The XGBoost model achieved the following results during evaluation:

| Metric | Score |
|---|---:|
| MAE | 150.22 |
| RMSE | 229.63 |
| R² Score | 0.9863 |

*These are the reported evaluation results on the project's test dataset.*

## 🏗️ Project Structure

```text
Smart-Traffic-Predictor/
│
├── main.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── traffic_prediction_model.pkl
├── traffic_xgboost.json
└── README.md
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Smart-Traffic-Predictor.git
cd Smart-Traffic-Predictor
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI server

```bash
uvicorn main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## 🐳 Run Using Docker

### 1. Build the Docker image

```bash
docker build -t smart-traffic-predictor .
```

### 2. Run the container

```bash
docker run -d --name smart-traffic-api -p 8001:8000 smart-traffic-predictor
```

### 3. Access the API

```text
http://localhost:8001/docs
```

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/predict` | Predict next-hour traffic volume |

### Sample Prediction Request

```json
{
  "date_time": "2018-09-30T08:00:00",
  "traffic_volume": 2500,
  "temp": 288.5,
  "rain_1h": 0.0,
  "snow_1h": 0.0,
  "clouds_all": 40,
  "holiday": "None",
  "weather_main": "Clear"
}
```

### Sample Response

```json
{
  "predicted_next_hour_traffic": 3205.02,
  "unit": "vehicles"
}
```

*Example prediction from a successful API test.*

## 🔮 Future Improvements

- Deploy the API to a cloud platform.
- Build an interactive traffic prediction dashboard.
- Integrate live traffic and weather data.
- Improve prediction performance through hyperparameter optimization.
- Add monitoring and logging.

## 👩‍💻 Author

**Hasini**

GitHub:https://github.com/Hasini20062024

---

<<<<<<< HEAD
⭐ If you find this project interesting, consider giving this repository a star!
=======
⭐ If you find this project interesting, consider giving this repository a star!
>>>>>>> 5fd60a6e651d963574dc005e684079711c837384
