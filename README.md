# Jenkins CI/CD Pipeline – Python Flask Application

## Project Overview

This project demonstrates the implementation of a Continuous Integration and Continuous Deployment (CI/CD) pipeline using Jenkins.

The pipeline automates the build, testing, code quality analysis, Docker image creation, and deployment of a Python Flask application.

## Technologies Used

- **Jenkins** – CI/CD automation
- **Git & GitHub** – Source code management
- **Python** – Application development
- **Flask** – Web framework
- **Docker** – Application containerization
- **Flake8** – Code quality analysis
- **Unittest** – Automated testing
- **Linux Ubuntu** – Server environment

## Project Architecture

GitHub Repository → Jenkins Pipeline → Build & Test → Code Quality → Docker Image → Deployment

## Pipeline Stages

The Jenkins pipeline includes the following stages:

1. **Checkout:** Retrieves source code from GitHub.
2. **Install Dependencies:** Installs Python dependencies and development tools.
3. **Build:** Prepares the Python application.
4. **Test:** Executes automated unit tests.
5. **Code Quality:** Checks Python code using Flake8.
6. **Build Docker Image:** Builds a Docker image for the application.
7. **Deploy Application:** Deploys the Flask application and verifies its availability.

## Pipeline Execution Screenshots

### Jenkins CI/CD Pipeline

All pipeline stages completed successfully, including testing, code quality checks, Docker image creation, and deployment.

![Jenkins Pipeline](screenshots/jenkins-pipeline.png)

### Application Health Check

The deployed Flask application returns a successful health status.

![Application Health](screenshots/application-health.png)


## Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Main application page |
| `/health` | Application health status |

## Project Structure

```text
jenkins-ci-demo/
│
├── Jenkinsfile
├── Dockerfile
├── app.py
├── test_app.py
├── requirements.txt
└── README.md
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/adembenmansour/jenkins-ci-demo.git
cd jenkins-ci-demo
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

## Docker

Build the Docker image:

```bash
docker build -t jenkins-ci-demo .
```

## Key Features

- Automated CI/CD pipeline.
- GitHub integration with Jenkins.
- Automated unit testing.
- Python code quality verification.
- Docker image generation.
- Application deployment and health verification.

## Author

**Adem Ben Mansour**

Master's Student in Network Engineering

Tunisia

- Email: adembenmansou99@gmail.com
- GitHub: https://github.com/adembenmansour

---

*This project was developed as part of my practical learning in DevOps, CI/CD automation, and containerization.*
