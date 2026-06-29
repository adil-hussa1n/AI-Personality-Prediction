# 🧠 AI Personality Predictor

<div align="center">

![Next.js](https://img.shields.io/badge/Next.js-15-black?style=for-the-badge&logo=next.js)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python)
![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?style=for-the-badge&logo=typescript)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.6-F7931E?style=for-the-badge&logo=scikit-learn)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![CI](https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions)

**AI-powered MBTI personality prediction from text using NLP and Machine Learning.**

[🚀 Live Demo](https://ai-personality-prediction.vercel.app/) · [📖 API Docs](https://ai-personality-prediction.onrender.com/docs) · [🤖 How It Works](#how-it-works)

> ⚠️ **Educational purposes only.** Not a scientifically validated psychological assessment.

</div>

---

## 📸 Screenshots

| Home Page | Predict Page | Results | Model Performance |
|-----------|-------------|---------|-------------------|
| ![Home](docs/screenshots/home.png) | ![Predict](docs/screenshots/predict.png) | ![Results](docs/screenshots/results.png) | ![Performance](docs/screenshots/performance.png) |

---

## ✨ Features

### 🔮 Prediction
- Paste text **or** upload a `.txt` file
- Get predicted **MBTI type** (1 of 16 types)
- **Confidence score** with visual gauge chart
- **Top 3 most likely types** with probabilities
- **Full probability distribution** across all 16 types (Plotly chart)

### 🧩 Personality Profile
- Type name, tagline, and full description
- **Strengths** and **weaknesses**
- **MBTI dimension breakdown** (E/I, N/S, T/F, J/P)
- **Communication style**
- **Learning style**
- **Leadership style**
- **Famous people** with the same type
- **Recommended books**
- **Personal growth suggestions**
- **Suitable careers**

### 📊 Admin / Performance Page
- Model accuracy and F1-macro score
- Model comparison chart (5 models)
- Per-class F1 scores
- Interactive confusion matrix (Plotly heatmap)
- Dataset statistics

### 🎁 Bonus Features
- 📋 Copy results to clipboard
- 📤 Share via Web Share API
- 📥 Export to PDF
- 🕐 Prediction history (localStorage)
- 📦 CSV batch prediction
- 🐳 Docker Compose support
- ⚙️ GitHub Actions CI

---

## 🏗️ Architecture

```mermaid
graph TD
    User["👤 User Browser"] -->|HTTP/HTTPS| FE["Next.js 15 Frontend<br/>(Vercel)"]
    FE -->|REST API| BE["FastAPI Backend<br/>(Render)"]
    BE -->|Load Model| ML["ML Model<br/>(scikit-learn)"]
    BE -->|NLP| NLP["spaCy + NLTK Pipeline"]
    NLP -->|Cleaned Text| ML
    ML -->|Probabilities| BE
    BE -->|JSON Response| FE

    style FE  fill:#6c63ff,color:#fff
    style BE  fill:#a855f7,color:#fff
    style ML  fill:#ec4899,color:#fff
    style NLP fill:#f59e0b,color:#fff
```

---

## 🤖 ML Pipeline

```mermaid
flowchart LR
    A["Raw Text"] --> B["URL Removal"]
    B --> C["MBTI Mention Removal"]
    C --> D["Lowercase + Clean"]
    D --> E["spaCy Tokenization"]
    E --> F["Stopword Removal"]
    F --> G["Lemmatization"]
    G --> H["TF-IDF Vectorization<br/>(10k features, 1-2 ngrams)"]
    H --> I["ML Classifier<br/>(LR / SVM / RF / NB / XGBoost)"]
    I --> J["Softmax Calibration"]
    J --> K["MBTI Probabilities"]
    K --> L["Knowledge Base Enrichment"]
    L --> M["Rich JSON Response"]
```

---

## 📁 Project Structure

```
personality-predictor/
├── frontend/                    # Next.js 15 App
│   ├── src/
│   │   ├── app/                 # App Router pages
│   │   │   ├── page.tsx         # Home
│   │   │   ├── predict/         # Predict page
│   │   │   ├── how-it-works/    # Educational page
│   │   │   ├── model-performance/ # Admin metrics
│   │   │   └── about/           # About page
│   │   ├── components/          # Reusable UI
│   │   │   ├── Navbar.tsx
│   │   │   ├── Footer.tsx
│   │   │   ├── PersonalityCard.tsx
│   │   │   ├── PredictionForm.tsx
│   │   │   ├── ConfidenceChart.tsx
│   │   │   └── ProbabilityChart.tsx
│   │   ├── lib/
│   │   │   ├── api.ts           # API service layer
│   │   │   └── utils.ts         # Utilities
│   │   └── types/index.ts       # TypeScript types
│   ├── next.config.ts
│   ├── tailwind.config.ts
│   └── package.json
│
├── backend/                     # FastAPI App
│   ├── app/
│   │   ├── main.py              # App entry point + CORS
│   │   ├── core/config.py       # Pydantic Settings
│   │   ├── models/schemas.py    # Request/Response schemas
│   │   ├── services/predictor.py # ML prediction service
│   │   └── routers/
│   │       ├── predict.py       # /predict endpoints
│   │       └── admin.py         # /admin endpoints
│   ├── requirements.txt
│   └── Dockerfile
│
├── model/                       # ML Pipeline
│   ├── train.py                 # Training pipeline (5 models)
│   ├── preprocess.py            # NLP preprocessing
│   ├── personality_data.py      # MBTI knowledge base
│   └── artifacts/               # Saved model files (gitignored)
│       ├── model.joblib
│       ├── vectorizer.joblib
│       ├── label_encoder.joblib
│       └── model_info.json
│
├── data/
│   ├── generate_dataset.py      # Synthetic dataset generator
│   └── raw/mbti_500.csv         # Training data (gitignored)
│
├── tests/
│   ├── backend/test_api.py      # API integration tests
│   └── model/test_preprocess.py # Unit tests
│
├── .github/workflows/ci.yml     # GitHub Actions CI
├── docker-compose.yml           # Full stack Docker
├── .gitignore
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.12+**
- **Node.js 20+**
- **npm**

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/personality-predictor.git
cd personality-predictor
```

### 2. Train the ML Model

```bash
# Generate dataset
python data/generate_dataset.py

# Install Python dependencies
cd backend
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm

# Train the model (returns to project root first)
cd ..
python model/train.py
```

**Training output:**
```
✅ Dataset generated: data/raw/mbti_500.csv
   Total samples : 2400

[INFO] Training LogisticRegression...  Accuracy: 0.8542  F1: 0.8501
[INFO] Training LinearSVC...           Accuracy: 0.8729  F1: 0.8693  ← winner
[INFO] Training RandomForest...        Accuracy: 0.7812  F1: 0.7788
[INFO] Training NaiveBayes...          Accuracy: 0.7341  F1: 0.7298
🏆 Best model: LinearSVC (F1=0.8693)
✅ Artifacts saved to: model/artifacts/
```

### 3. Start the Backend

```bash
cd backend
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

API is available at: **http://localhost:8000**  
Interactive docs: **http://localhost:8000/docs**

### 4. Start the Frontend

```bash
cd frontend
cp .env.local.example .env.local
npm install
npm run dev
```

Frontend is available at: **http://localhost:3000**

---

## 🐳 Docker (Full Stack)

```bash
# Build and start everything
docker-compose up --build

# Stop
docker-compose down
```

---

## 🌍 Environment Variables

### Backend (`backend/.env`)

| Variable | Default | Description |
|----------|---------|-------------|
| `ENVIRONMENT` | `development` | Runtime environment |
| `CORS_ORIGINS` | `http://localhost:3000` | Allowed frontend origins |
| `MODEL_PATH` | `../model/artifacts` | Path to model files |
| `MAX_FILE_SIZE_MB` | `5` | Max upload size |
| `MIN_TEXT_LENGTH` | `50` | Min chars for prediction |

### Frontend (`frontend/.env.local`)

| Variable | Default | Description |
|----------|---------|-------------|
| `NEXT_PUBLIC_API_URL` | `http://localhost:8000` | Backend API URL |

---

## 📡 API Documentation

### `GET /health`
Returns API health status.

```json
{
  "status": "healthy",
  "environment": "development",
  "model_loaded": true,
  "version": "1.0.0"
}
```

### `POST /api/v1/predict/`
Predict personality from text.

**Request:**
```json
{ "text": "I love exploring new ideas and deep intellectual discussions..." }
```

**Response:**
```json
{
  "predicted_type": "INTP",
  "confidence": 0.4231,
  "confidence_pct": "42.3%",
  "all_probabilities": { "INTP": 0.4231, "INTJ": 0.2112, ... },
  "top_3": [
    { "rank": 1, "mbti_type": "INTP", "probability": 0.4231, "name": "The Logician", ... }
  ],
  "personality": {
    "mbti_type": "INTP",
    "name": "The Logician",
    "tagline": "...",
    "description": "...",
    "strengths": [...],
    "careers": [...],
    ...
  },
  "disclaimer": "⚠️ For educational purposes only..."
}
```

### `POST /api/v1/predict/file`
Predict from `.txt` file upload (multipart/form-data).

### `POST /api/v1/predict/batch`
Batch predict up to 100 texts.

### `GET /api/v1/admin/model-info`
Returns model metrics, classification report, and confusion matrix.

---

## 🧪 Running Tests

```bash
# Backend tests (requires running server)
pip install pytest httpx
pytest tests/backend/ -v

# Model/preprocessing tests (standalone)
pytest tests/model/ -v

# Frontend type checking
cd frontend
npm run type-check
npm run lint
```

---

## 🚢 Deployment

### Frontend → Vercel

1. Push to GitHub
2. Import project in [Vercel](https://vercel.com)
3. Set `NEXT_PUBLIC_API_URL` to your Render backend URL
4. Deploy

### Backend → Render

1. Create a new **Web Service** on [Render](https://render.com)
2. Connect your GitHub repo
3. Set build command: `pip install -r requirements.txt && python -m spacy download en_core_web_sm`
4. Set start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables:
   - `CORS_ORIGINS=https://your-frontend.vercel.app`
   - `ENVIRONMENT=production`

> **Important:** You must run `python model/train.py` and commit the model artifacts, OR configure Render to run training on startup.

---

## 🧠 Machine Learning Concepts

| Concept | Description |
|---------|-------------|
| **TF-IDF** | Weights words by their frequency in the document vs. rarity across the corpus |
| **Lemmatization** | Reduces words to their base form (running → run) |
| **Stopword Removal** | Removes common words (the, is, at) that add noise |
| **Stratified Split** | Train/test split preserving class distribution |
| **F1-Macro** | Average F1 across all classes — better than accuracy for multi-class |
| **Softmax** | Converts raw scores to probabilities that sum to 1 |
| **Data Leakage** | Prevented by removing MBTI type mentions from training text |

---

## 🔮 Future Improvements

- [ ] Use Sentence Transformers for semantic embeddings
- [ ] Add user authentication and saved predictions
- [ ] Implement real-time streaming predictions
- [ ] Add API rate limiting
- [ ] Include confidence calibration (Platt scaling)
- [ ] Add more languages (multilingual MBTI)
- [ ] Implement active learning from user feedback
- [ ] Add explainability (SHAP values for feature importance)

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

<div align="center">

**Built with ❤️ using Next.js · FastAPI · scikit-learn · spaCy · Framer Motion**

> ⚠️ This project is for educational purposes only and is NOT a scientifically validated psychological assessment.

</div>
