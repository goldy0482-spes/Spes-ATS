# FastAPI MVP Scaffold

This project is a minimal FastAPI service that provides a basic structure for a Python backend application. It includes a simple API with a few endpoints, unit tests, Docker containerization, and a CI/CD pipeline using GitHub Actions.

## Project Overview

The service has the following endpoints:
- `GET /api/v1/health`: A health check endpoint.
- `POST /api/v1/candidate/resume`: An endpoint to upload a resume file.
- `POST /api/v1/internal/ai/structure-jd`: An endpoint to process a job description text.

## Getting Started

### Prerequisites

- Docker
- Docker Compose

### Running the Service

1.  **Clone the repository:**
    ```sh
    git clone <repository-url>
    cd <repository-name>
    ```

2.  **Run the service using Docker Compose:**
    ```sh
    docker-compose -f infra/docker-compose.yml up --build
    ```
    The API will be available at `http://localhost:8000`.

### Running Tests

To run the tests locally, you need to have Python 3.11 and Poetry installed.

1.  **Install dependencies:**
    ```sh
    cd backend
    poetry install
    ```

2.  **Run tests:**
    ```sh
    cd backend
    poetry run pytest --cov=app
    ```

## API Endpoints

### Health Check

- **URL:** `/api/v1/health`
- **Method:** `GET`
- **Success Response:**
  - **Code:** 200
  - **Content:** `{"ok":true}`
- **`curl` Example:**
  ```sh
  curl -X GET http://localhost:8000/api/v1/health
  ```

### Upload Resume

- **URL:** `/api/v1/candidate/resume`
- **Method:** `POST`
- **Form Data:** `file` (the resume file)
- **Success Response:**
  - **Code:** 200
  - **Content:** `{ "filename": "my_resume.pdf", "parsed": { "skills": ["Python"], "exp_years": 3 } }`
- **`curl` Example:**
  ```sh
  curl -X POST -F "file=@/path/to/your/resume.pdf" http://localhost:8000/api/v1/candidate/resume
  ```

### Structure Job Description

- **URL:** `/api/v1/internal/ai/structure-jd`
- **Method:** `POST`
- **Body:**
  ```json
  {
    "text": "We are looking for a Software Engineer with experience in Python and FastAPI."
  }
  ```
- **Success Response:**
  - **Code:** 200
  - **Content:** `{ "title": "Software Engineer", "skills": ["Python", "FastAPI"], "location": "Remote" }`
- **`curl` Example:**
  ```sh
  curl -X POST -H "Content-Type: application/json" \
  -d '{"text": "We are looking for a Software Engineer with experience in Python and FastAPI."}' \
  http://localhost:8000/api/v1/internal/ai/structure-jd
  ```