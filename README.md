# Study GenAI – Intelligent Personalised Learning Assistant

An AI-powered personalised learning assistant that helps students learn effectively through customised study plans, interactive quizzes, and adaptive learning experiences.

## Overview

Study GenAI is designed to make learning smarter and more engaging. It uses Generative AI to provide personalised learning support based on students' learning needs and progress.

The application helps students understand concepts, practice questions, and improve their knowledge through an interactive AI-powered learning environment.

## Features

- **Personalised Learning Plans** – Generate customised study plans based on learning goals.
- **AI-Powered Quiz Generation** – Create quizzes to test understanding.
- **Interactive MCQs** – Answer questions and receive feedback.
- **Adaptive Learning** – Adjust learning activities based on student performance.
- **Progress Tracking** – Monitor learning progress.
- **Learning Reports** – Review performance and identify areas for improvement.

## Technologies Used

- Python
- Generative AI
- Gemini API
- Streamlit
- HTML and CSS

## Project Structure

```text
Study-genai-intelligent-personalised-Learning-Assistant/
│
├── app.py
├── ai_engine.py
├── prompts.py
├── test_gemini.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sanjana-coder-dev/Study-genai-intelligent-personalised-Learning-Assistant.git
```

### 2. Navigate to the Project

```bash
cd Study-genai-intelligent-personalised-Learning-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Key

Create a `.env` file in the project root and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

**Important:** Never upload your `.env` file or API key to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

## How It Works

1. The student enters their learning topic or goal.
2. The AI generates a personalised learning plan.
3. The student practices through AI-generated quizzes.
4. The application provides feedback and tracks progress.
5. The student reviews their learning performance.

## Future Enhancements

- Student login and authentication
- More advanced adaptive learning algorithms
- Learning history and dashboard
- PDF-based learning materials
- Additional AI-powered learning features

## Author

Sanjana

CSE Student | AI and Generative AI Enthusiast

## License

This project is developed for educational and learning purposes.
