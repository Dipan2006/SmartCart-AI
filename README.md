# 🛒 SmartCart AI – AI-Powered Shopping Assistant

SmartCart AI is an AI-powered shopping assistant that helps users find suitable products according to their budget and requirements.

## 🚀 Features

- Search products by category.
- Filter products according to budget.
- Browse laptops, mobiles, tablets and headphones.
- Get AI-powered product recommendations through a chatbot.
- Compare different products.

## 🛠️ Technology Stack

- Python
- FastAPI
- Streamlit
- SQLite
- SQLAlchemy
- Groq API
- Large Language Model (LLM)

## 📂 Project Structure

```text
SmartCart-AI/
│
├── backend/
│   └── app/
│       ├── main.py
│       ├── database.py
│       ├── models.py
│       ├── products.py
│       └── ai_engine.py
│
├── frontend/
│   └── app.py
│
├── .gitignore
└── README.md
```

## ⚙️ Main Functionalities

**1. Product Search:** Users can browse products by category.

**2. Budget Filtering:** Users can find products within their preferred budget.

**3. AI Chatbot:** The chatbot provides product recommendations based on user requirements.

**4. Product Comparison:** Users can compare different products.

## 🎯 Project Objective

The main objective of SmartCart AI is to make online shopping easier, smarter and more convenient through AI-based recommendations.

## 👨‍💻 Developed As

A college group project using Python and AI technologies.

## ⚠️ Note

Product information and prices are sample/demo data. Live market price tracking is not currently implemented.
## 💻 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Dipan2006/SmartCart-AI.git
cd SmartCart-AI
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file inside the backend folder and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Run the backend:

```bash
uvicorn app.main:app --reload
```

Backend API documentation:

http://127.0.0.1:8000/docs

### 3. Frontend Setup

Open a second terminal:

```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

Open the application:

http://localhost:8501

## 🔐 Security

Never upload your API keys or `.env` files to GitHub.

## 📌 Future Improvements

- Live product price tracking.
- More product categories.
- Improved AI recommendations.
- Better user interface.
