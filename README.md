# SmartDiningAI

## Project Overview

SmartDiningAI is a web-based restaurant recommendation system developed using Flask and SQLite. The application helps users discover restaurants based on ratings, reviews, favorites, and personalized recommendation analysis.

Unlike a traditional restaurant directory, SmartDiningAI integrates Generative AI (OpenAI GPT-4.1 mini) to generate natural-language recommendation explanations, providing users with more intelligent and human-friendly restaurant suggestions.

This project was developed as the final project for CS487 Software Engineering.

---

## Features

### User Management

- User Login
- User Profile
- Session Management

### Restaurant Management

- Browse Restaurants
- Restaurant Details
- Restaurant Statistics

### Search

- Search restaurants by name
- Search restaurants by cuisine
- Filter by minimum rating

### Favorites

- Add restaurants to favorites
- Remove favorites
- Favorite statistics

### Reviews

- View restaurant reviews
- Review statistics
- Average ratings

### Dashboard

- Restaurant statistics
- Review statistics
- Favorite statistics
- Top-rated restaurants
- AI dashboard summary

### Smart Recommendation Engine

The recommendation engine evaluates restaurants using multiple factors:

- Restaurant rating
- Average review score
- Number of reviews
- Favorite count
- AI analysis score
- Confidence score

Each recommendation includes:

- Recommendation score
- Confidence level
- Feature tags
- Recommendation explanation

### OpenAI Integration

SmartDiningAI integrates the OpenAI GPT-4.1 mini API.

The system uses Large Language Models (LLM) to generate natural-language restaurant recommendation explanations based on restaurant information including:

- Restaurant name
- Cuisine
- Rating
- Description

This satisfies the Generative AI requirement of the final project.

---

## Technology Stack

Backend

- Python 3.11
- Flask
- SQLAlchemy
- SQLite

Frontend

- HTML5
- Bootstrap 5
- Jinja2

AI

- OpenAI API
- GPT-4.1 mini

---

## Project Structure

```
source_code/

│
├── app/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── templates/
│   └── static/
│
├── data/
├── instance/
├── config.py
├── app.py
├── requirements.txt
└── README.md
```

---

## Installation

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file inside the project root.

Example:

```text
OPENAI_API_KEY=your_openai_api_key
```

---

## Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

## AI Recommendation Workflow

```
Restaurant Database
        │
        ▼
Recommendation Engine
        │
        ▼
Restaurant Ranking
        │
        ▼
OpenAI GPT-4.1 mini
        │
        ▼
Natural Language Recommendation
        │
        ▼
Recommendation Page
```

---

## Project Highlights

- Layered Software Architecture
- Service-based Design
- SQLAlchemy ORM
- Bootstrap Responsive UI
- Personalized Recommendation Engine
- Explainable AI Recommendation
- OpenAI GPT-4.1 mini Integration

---

## Future Improvements

Possible future enhancements include:

- Real-time location recommendation
- Google Maps integration
- Restaurant image recognition
- Personalized recommendation history
- Multi-user collaborative filtering
- Recommendation caching
- More advanced AI reasoning

---

## Authors

CS487 Final Project

Illinois Institute of Technology

SmartDiningAI Team

---

## License

This project is developed for educational purposes only.