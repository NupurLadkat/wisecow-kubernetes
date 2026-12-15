# Wisecow Application – Docker, Kubernetes & CI/CD Deployment

A containerized deployment of the Wisecow web application on Kubernetes using Docker, GitHub Actions, and HTTPS/TLS encryption.

## Project Overview

The Wisecow application is a simple web server that displays random fortunes using `fortune` and `cowsay`.

This project demonstrates containerization, Kubernetes orchestration, automated CI/CD, and secure HTTPS communication.

## Architecture

```mermaid
flowchart TD
    A[Developer pushes code to GitHub] --> B[GitHub Actions CI]
    B --> C[Build Docker Image]
    C --> D[Push Image to Docker Hub]
    D --> E[Self-hosted GitHub Actions Runner]
    E --> F[Deploy to Minikube]
    F --> G[Kubernetes Deployment]
    G --> H[Wisecow Pod]
    H --> I[Kubernetes Service]
    I --> J[NGINX Ingress]
    J --> K[HTTPS - TLS]
    K --> L[Browser]
```

## Technologies Used

- AWS/Cloud: Not required for this local Kubernetes deployment
- Docker – Containerization
- Kubernetes – Application orchestration
- Minikube – Local Kubernetes cluster
- Docker Hub – Container image registry
- GitHub Actions – CI/CD automation
- NGINX Ingress Controller – Application routing
- mkcert – Local TLS certificate generation
- macOS – Development environment

## Project Structure

```text
wisecow/
├── .github/
│   └── workflows/
│       └── ci-cd.yaml
├── k8s/
│   ├── namespace.yaml
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── .dockerignore
├── .gitignore
├── Dockerfile
├── wisecow.sh
├── LICENSE
└── README.md
```

## Application Prerequisites

For a Debian/Ubuntu environment:

```bash
sudo apt-get update
sudo apt-get install -y fortune-mod fortunes-min cowsay netcat-openbsd
```

## Docker Setup

Build the Docker image:

```bash
docker build -t wisecow:1.0 .
```

Run the application:

```bash
docker run -d --name wisecow-container -p 4499:4499 wisecow:1.0
```

Test the application:

```bash
curl http://localhost:4499
```

Docker Hub image:

https://hub.docker.com/r/nupur2906/wisecow

## Kubernetes Deployment

Start Minikube:

```bash
minikube start --driver=docker
```

Apply the Kubernetes manifests:

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Verify the deployment:

```bash
kubectl get pods -n wisecow
kubectl get deployments -n wisecow
kubectl get services -n wisecow
```

## HTTPS and TLS Configuration

Enable the NGINX Ingress Controller:

```bash
minikube addons enable ingress
```

Install mkcert and generate a local certificate:

```bash
mkcert -install

mkcert -cert-file wisecow.test.pem \
-key-file wisecow.test-key.pem wisecow.test
```

Create a Kubernetes TLS secret:

```bash
kubectl create secret tls wisecow-tls \
--cert=wisecow.test.pem \
--key=wisecow.test-key.pem \
-n wisecow
```

Apply the Ingress configuration:

```bash
kubectl apply -f k8s/ingress.yaml
```

Add the local hostname:

```bash
echo "127.0.0.1 wisecow.test" | sudo tee -a /etc/hosts
```

Access the application:

https://wisecow.test

**Note:** The certificate generated with mkcert is trusted by the local development machine. It is not a publicly trusted production certificate.

Keep TLS private keys out of Git. The certificate and key files are excluded using `.gitignore`.

## GitHub Actions CI/CD Pipeline

The GitHub Actions workflow automates the build, push, and deployment process.

### Continuous Integration (CI)

1. Triggered when code is pushed to the `main` branch.
2. Checks out the repository.
3. Builds the Docker image for AMD64 and ARM64.
4. Authenticates with Docker Hub using GitHub Secrets.
5. Pushes the `latest` and commit-specific image tags to Docker Hub.

### Continuous Deployment (CD)

1. Runs after the CI job succeeds.
2. Uses a self-hosted macOS ARM64 GitHub Actions runner.
3. Connects to the local Minikube Kubernetes cluster.
4. Updates the Kubernetes Deployment with the new image.
5. Verifies the rollout and running pods.

### GitHub Secrets

Configure these repository secrets:

| Secret | Purpose |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub username |
| `DOCKERHUB_TOKEN` | Docker Hub access token |

Never commit passwords, access tokens, or private keys to the repository.

**Important:** The self-hosted runner must be online and have access to the Minikube cluster for CD deployment.

## Verification

Check Kubernetes resources:

```bash
kubectl get all -n wisecow
```

Check the Ingress:

```bash
kubectl get ingress -n wisecow
```

Check the HTTPS response:

```bash
curl -I https://wisecow.test
```

Expected HTTP response:

```text
HTTP/2 200
```

## Project Deliverables

- Dockerfile for containerizing the Wisecow application.
- Kubernetes Namespace, Deployment, Service, and Ingress manifests.
- Docker image published on Docker Hub.
- GitHub Actions CI/CD workflow.
- HTTPS communication using TLS certificates.
- Successful application deployment on Minikube.

## Author

**Nupur Ladkat**

GitHub: https://github.com/NupurLadkat

Docker Hub: https://hub.docker.com/r/nupur2906/wisecow
