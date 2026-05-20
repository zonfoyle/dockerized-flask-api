
# Dockerized Flask API

A lightweight Flask API containerized with Docker and managed using Docker Compose.

This project was built to strengthen my understanding of containerization, local development environments, and deployment workflows commonly used in cloud and DevOps engineering. After working heavily with AWS infrastructure automation and Terraform, I wanted to better understand how applications themselves are packaged, deployed, and managed consistently across environments.

Instead of deploying directly onto a local machine or virtual server, this project uses Docker to isolate the application and its dependencies into a portable container. This approach improves consistency across systems and reduces the common “works on my machine” problem that often appears during development and deployment.

## Project Goals

The main goals of this project were:

* Learn how Docker containers are built and managed
* Understand container networking and port mapping
* Run a Flask application inside a containerized environment
* Use Docker Compose to simplify local orchestration
* Practice development workflows used in cloud and DevOps environments
* Build a reusable and portable application setup

## Why Flask and Docker

I chose Flask because it provides a simple and lightweight way to expose API endpoints without unnecessary complexity. Since the focus of this project was containerization and deployment workflows, I wanted an application stack that was easy to understand and fast to iterate on.

Docker was chosen because containers are now a standard part of modern infrastructure and application delivery. Many cloud and DevOps workflows rely on containerized applications for consistency, scalability, and portability.

## Architecture

Browser Request
↓
Docker Port Mapping
↓
Flask Container
↓
Python Flask API

## Features

* Dockerized Flask API
* Docker Compose configuration
* Environment variable support
* Health check endpoint
* Containerized local development workflow
* Logging for API requests
* Portable deployment configuration

## API Endpoints

### Root Endpoint

```bash
GET /
```

Example response:

```json
{
  "app": "Dockerized Flask API",
  "environment": "local",
  "message": "Hello from Zonique's Dockerized Flask API"
}
```

### Health Endpoint

```bash
GET /health
```

Example response:

```json
{
  "status": "healthy"
}
```

## Running the Project

### Build and start the container

```bash
docker compose up --build
```

### Stop the container

```bash
docker compose down
```

### Access the application

```bash
http://localhost:5050
```

## Project Structure

```bash
dockerized-flask-api/
│
├── app/
│   └── main.py
│
├── screenshots/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
```

## Screenshots

### Flask API Response

![Flask API Response](screenshots/flask-api-browser.png)

### Health Endpoint

![Health Endpoint](screenshots/health-endpoint.png)

### Docker Container Running

![Docker Container Running](screenshots/docker-container-running.png)

### Docker Desktop Container View

![Docker Desktop Container View](screenshots/docker-desktop-container.png)

## Tradeoffs and Lessons Learned

One tradeoff in this project was choosing simplicity over production-level complexity. Flask was intentionally selected because it allowed me to focus more on Docker concepts and container workflows rather than backend framework complexity.

Another important learning point was understanding port conflicts and container networking. During setup, I ran into issues where local ports were already in use, which helped reinforce how Docker maps ports between the host machine and the running container.

I also learned how Docker Compose simplifies multi-step container workflows by centralizing configuration, environment variables, and networking into a single file.

## Future Improvements

* Add a production-ready WSGI server such as Gunicorn
* Add container health checks
* Deploy the container to a cloud environment
* Add CI/CD automation for container builds
* Add Kubernetes deployment manifests
* Integrate monitoring and observability tooling
