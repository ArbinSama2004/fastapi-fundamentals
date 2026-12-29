# FastAPI Learning

A hands-on journey of learning **FastAPI** through practical implementations, following the [CampusX FastAPI playlist](https://www.youtube.com/playlist?list=PLKnIA16_RmvZ41tjbKB2ZnwchfniNsMuQ).

## About

This repository documents my learning and practical implementation of FastAPI, starting from the fundamentals of building REST APIs to more advanced concepts such as CRUD operations, Pydantic validation, database integration, Docker, and deployment.

Each topic is organized into separate directories to keep implementations structured and easy to follow.

## Topics

- FastAPI introduction and application setup
- HTTP methods (GET, POST, PUT, DELETE)
- Path and query parameters
- Pydantic and data validation
- Request body handling
- CRUD operations
- Machine Learning model serving
- API improvements
- Docker and containerization
- Deployment

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- Docker
- Streamlit

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/fastapi-learning.git
cd fastapi-learning
```

### 2. Create a virtual environment

```bash
python3 -m venv myenv
source .myenv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the FastAPI application

Navigate to the relevant topic directory and run:

```bash
uvicorn folder.python_script_without_extension:app --reload
```
`example: uvicorn 01_basics.basics:app --reload`

### 5. Run Streamlit

```bash
streamlit run 07_ml_model_serving/frontend.py
```

### 5. Explore API documentation

Once the application is running, visit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Learning Resource

[FastAPI for Machine Learning – CampusX](https://www.youtube.com/playlist?list=PLKnIA16_RmvZ41tjbKB2ZnwchfniNsMuQ)