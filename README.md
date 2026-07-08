# 🎓 AI Course Recommendation Agent

## Overview

The AI Course Recommendation Agent helps students identify an effective learning path based on their educational background, current skills, and career goals.

The application uses the Groq API with the Llama 3.1 model to generate personalized recommendations.

---

## Features

- AI-powered personalized recommendations
- Streamlit web interface
- Uses Groq Llama 3.1 model
- Considers:
  - Educational Background
  - Current Skills
  - Career Goal

---

## Technologies Used

- Python
- Streamlit
- Groq API
- Llama 3.1
- python-dotenv

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```text
GROQ_API_KEY=your_api_key
```

Run the application:

```bash
streamlit run app.py
```

---

## Sample Input

Name:
Deepika

Educational Background:
BE Computer Science

Current Skills:
Python, SQL

Career Goal:
AI Engineer

---

## Sample Output

- Python for AI
- Machine Learning
- Deep Learning
- Natural Language Processing
- Git & GitHub

(The exact recommendations may vary because they are AI-generated.)

---

## Project Structure

```
course-recommendation-agent/
│── app.py
│── recommender.py
│── courses.json
│── requirements.txt
│── README.md
│── .env
```

---

## Future Improvements

- User authentication
- Save recommendation history
- Course links and certifications
- Learning progress tracking

---

## Author

Deepika Poojary