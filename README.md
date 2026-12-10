# 🚀 FastAPI Learning Lab

A hands-on learning repository dedicated to exploring **FastAPI, Python backend development, REST APIs, and Docker containerization**.

This repository documents my practical learning journey, covering fundamental concepts, API development, implementation exercises, and containerized deployment.

## 🎯 Objectives

- Understand FastAPI fundamentals and architecture.
- Build RESTful APIs using Python.
- Understand HTTP methods and status codes.
- Implement request validation and response models.
- Explore API documentation using Swagger UI.
- Learn application configuration and environment variables.
- Containerize FastAPI applications using Docker.
- Run and manage applications inside Docker containers.
- Understand backend development and deployment workflows.

## 🛠️ Tech Stack

| Technology   | Purpose                      |
| ------------ | ---------------------------- |
| Python       | Programming Language         |
| FastAPI      | Backend API Framework        |
| Uvicorn      | ASGI Server                  |
| Pydantic     | Data Validation              |
| Docker       | Application Containerization |
| Git & GitHub | Version Control              |

## 📚 Topics Covered

### 1. FastAPI Fundamentals

- Introduction to FastAPI
- Project setup and environment configuration
- Creating the first FastAPI application
- Running applications using Uvicorn
- Automatic API documentation

### 2. REST API Development

- GET, POST, PUT, PATCH and DELETE
- Path parameters
- Query parameters
- Request bodies
- HTTP status codes
- Response handling

### 3. Data Validation

- Pydantic models
- Request validation
- Response models
- Data types and optional fields

### 4. API Documentation

- Swagger UI
- ReDoc
- OpenAPI specification

### 5. Docker & Deployment

- Introduction to Docker
- Understanding Dockerfiles
- Creating Docker images
- Running Docker containers
- Port mapping
- Container lifecycle management
- Running FastAPI inside Docker

## 📁 Project Structure

```text
fastapi-learning-lab/
│
├── basics/
│   └── main.py
│
├── api-practice/
│   └── main.py
│
├── docker/
│   ├── Dockerfile
│   └── .dockerignore
│
├── requirements.txt
├── .gitignore
└── README.md
```

*The structure will evolve as more practical exercises and projects are added.*

## ⚙️ Getting Started

### Prerequisites

- Python 3.10+
- pip
- Docker Desktop
- Visual Studio Code

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/fastapi-learning-lab.git

cd fastapi-learning-lab
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the FastAPI Application

```bash
uvicorn main:app --reload
```

### 5. Explore API Documentation

Once the application is running:

- Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## 🐳 Docker Deployment

Build the Docker image:

```bash
docker build -t fastapi-learning-lab .
```

Run the Docker container:

```bash
docker run -d -p 8000:8000 --name fastapi-container fastapi-learning-lab
```

Check running containers:

```bash
docker ps
```

Stop the container:

```bash
docker stop fastapi-container
```

Remove the container:

```bash
docker rm fastapi-container
```

Access the application:

[http://localhost:8000/docs](http://localhost:8000/docs)

## 📈 Learning Progress

- [ ] Python environment setup
- [ ] FastAPI project initialization
- [ ] Hands-on API development
- [ ] Docker introduction and containerization
- [ ] FastAPI deployment using Docker
- [ ] Database integration
- [ ] Authentication and authorization
- [ ] Advanced FastAPI concepts
- [ ] Docker Compose
- [ ] Cloud deployment

*Progress will be updated as I explore and implement new concepts.*

## 🎯 Goal

Build a strong foundation in Python backend development and understand how modern APIs are developed, containerized, and deployed in real-world environments.

---

**Learning by building. Improving through implementation.** 🚀

