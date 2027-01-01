
# Website Reliability and Auto-Recovery Platform

## Project Overview

This project is designed to monitor website availability
and automatically recover a failed application.

It uses Python to monitor the website health endpoint
and Docker to restart the application when failures
are detected.

## Technologies Used

- Python
- Flask
- Docker
- Git
- GitHub
- Linux (planned for cloud deployment)
- AWS EC2 (planned for cloud deployment)

## Project Features

- Flask web application
- Health check endpoint
- Docker containerization
- Automated website monitoring
- Failure detection
- Automatic Docker container restart
- Recovery verification
- Logging and error tracking

## Project Architecture

User
  |
  v
Flask Web Application
  |
  v
Docker Container
  |
  v
Python Monitoring Script
  |
  v
Health Check
  |
  v
Failure Detection
  |
  v
Automatic Container Restart
  |
  v
Recovery Verification

## How to Run the Project

### 1. Clone the repository

git clone https://github.com/tushar711/website-reliability-auto-recovery.git

### 2. Install dependencies

pip install -r requirements.txt

### 3. Build Docker image

docker build -t website-auto-recovery:v1 .

### 4. Start Docker container

docker run -d --name reliability-app -p 5000:5000 website-auto-recovery:v1

### 5. Start monitoring

python monitor.py

### 6. Access the application

http://localhost:5000

### 7. Health Check

http://localhost:5000/health

## Automatic Recovery

The monitoring script checks website availability
every 10 seconds.

After two consecutive failed checks, it attempts
to restart the Docker container.

The system then verifies whether the website
has recovered successfully.

## Author

Tushar Bharade      
