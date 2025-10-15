# 💖 Disease Risk Predictor (Full-Stack ML Project)

This is a **real-time Disease Risk Prediction system** built with **K-Nearest Neighbors (KNN)**. It is a **full-stack ML project** with a **FastAPI backend** for predictions and a **Streamlit frontend** for user interaction.

---

## 🔹 Features

- Predicts the risk of heart disease based on user health parameters.
- Real-time predictions using **FastAPI**.
- Interactive and user-friendly interface built with **Streamlit**.
- Model trained on the **Heart Disease dataset** from UCI/Kaggle.
- Full-stack architecture suitable for deployment.

---

## 📂 Folder Structure

```yaml
disease_risk_predictor_fullstack/
│
├── backend/
│   └── main.py              # FastAPI backend
│
├── frontend/
│   └── app.py               # Streamlit frontend
│
├── model/
│   ├── knn_model.pkl        # Trained KNN model
│   └── scaler.pkl           # StandardScaler for feature scaling
│
├── requirements_backend.txt
├── requirements_frontend.txt
└── README.md
```

## ⚙️ Installation & Usage

### 1. Clone the Repository

```bash
git clone https://github.com/pedddichandra/Disease_Risk_Predictor_Fullstack.git
cd Disease_Risk_Predictor_Fullstack
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Backend (FastAPI)

```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Run the Frontend (Streamlit)

In a new terminal:

```bash
cd frontend
streamlit run app.py
```

---

## 🚀 Usage

1. **Backend**: The FastAPI server will run on `http://localhost:8000`
2. **Frontend**: The Streamlit app will run on `http://localhost:8501`
3. **API Docs**: Visit `http://localhost:8000/docs` for interactive API documentation

---

## 📊 Model Details

- **Algorithm**: K-Nearest Neighbors (KNN)
- **Features**: 13 medical parameters (age, sex, chest pain type, etc.)
- **Target**: Binary classification (0 = No disease, 1 = Disease risk)
- **Preprocessing**: StandardScaler for feature normalization

---

## 🔧 API Endpoints

- `GET /` - Health check
- `POST /predict` - Disease risk prediction

### Prediction Request Format:
```json
{
  "age": 65,
  "sex": 1,
  "cp": 0,
  "trestbps": 120,
  "chol": 240,
  "fbs": 0,
  "restecg": 0,
  "thalach": 150,
  "exang": 0,
  "oldpeak": 1.0,
  "slope": 0,
  "ca": 0,
  "thal": 0
}
```

---

## ⚠️ Disclaimer

This project is for educational purposes only. It should not be used as a substitute for professional medical advice.

---

**Built with ❤️ using FastAPI, Streamlit, and Scikit-learn**