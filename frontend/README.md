v# 🍎 NUTRISCAN-AI – Intelligent Food Recognition & Nutrition Analysis

**NUTRISCAN-AI** is an AI-powered food recognition platform that identifies food items from uploaded images and provides intelligent food analysis.

## 🚀 Features

- 📸 Food Image Upload
- 🤖 AI-Based Food Recognition
- 🎯 Prediction Confidence Score
- 🍕 Multiple Food Category Detection
- 📊 Alternative Food Predictions
- 🥗 Nutrition Analysis (planned)
- 📱 Responsive User Interface
- ⚡ FastAPI-Based Backend

## 🧠 Food Categories

The initial dataset is organized into 10 categories:

1. Pizza
2. Burger
3. Sushi
4. Pasta
5. Dosa
6. Idli
7. Biryani
8. Salad
9. Sandwich
10. French Fries

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js, Vite |
| Backend | Python, FastAPI |
| AI / ML | Python, OpenCV |
| Image Processing | Pillow |
| API | REST API |
| Version Control | Git & GitHub |

## 📁 Project Structure

```text
NUTRISCAN-AI/
│
├── backend/
│   ├── app/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── datasets/
│   ├── train/
│   ├── test/
│   └── validation/
│
├── docs/
├── research/
└── README.md
```

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/YOUR-USERNAME/NUTRISCAN-AI.git
cd NUTRISCAN-AI
```

### 2. Backend Setup

```bash
cd backend
python -m venv .venv
```

Activate on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start backend:

```bash
uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

## 🔬 Project Objective

The main objective of NUTRISCAN-AI is to simplify food identification using artificial intelligence and image processing.

The platform aims to help users understand food items through automated recognition and nutrition-related insights.

## 🔮 Future Enhancements

- Advanced deep-learning food classification
- Expanded food image dataset
- Calorie estimation
- Protein, carbohydrate and fat analysis
- Personalized food recommendations
- Daily nutrition tracking
- Food history dashboard

## 👨‍💻 Developer

**NUTRISCAN-AI**

AI-Powered Food Recognition & Nutrition Analysis

## 📄 License

This project is intended for educational and research purposes. A license can be added when the project is published.
