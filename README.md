# Django DevOps Task

This repository contains a Django project prepared as part of a DevOps task.
The goal of this task is to demonstrate basic DevOps concepts such as Docker,
Kubernetes, and Nginx using a simple and clear setup.

---

## Project Description

The project is a Django application that runs in two environments:

- **Dev environment** using Docker
- **Main (Production) environment** using Kubernetes

Both environments run the same application but are deployed in different ways.

---

## Technologies Used

- Python / Django
- Docker
- Kubernetes (K3s)
- Nginx
- AWS EC2 (Ubuntu 24.04)

---

## Environments

### Dev Environment
- Runs as a Docker container
- Application runs on port **4000**
- Accessible through Nginx on port **8080**

### Main Environment
- Runs as a Kubernetes Deployment
- Application runs on port **3000**
- Exposed using a Kubernetes NodePort service
- Accessible through Nginx on port **80**

---

## Docker

A single Dockerfile is used to build the application image.
The application port is controlled using an environment variable.

Example:
```bash
docker build -t django-dev .
docker run -e PORT=4000 -p 4000:4000 django-dev
