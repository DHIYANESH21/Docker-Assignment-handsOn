# Docker Hands-On Assignment

This project contains the practical tasks I completed as part of my Docker assignment using Ubuntu and Docker.

## Folder Structure

- `part1` - Basic Docker commands
- `part2/static-site` - Simple website using Nginx
- `part2/python-app` - Python Flask application
- `part3` - Docker volumes and bind mounts
- `part4` - Docker bridge networking
- `part5` - Docker Compose application using Flask, MySQL and Adminer

## How to Run

### Part 2 - Static Website

```bash
cd part2/static-site
docker build -t dhiyanesh/static-site:v1 .
docker run -d --name static-web -p 8081:80 dhiyanesh/static-site:v1
```

Open http://localhost:8081

### Part 2 - Python Flask App

```bash
cd part2/python-app
docker build -t dhiyanesh/flask-app:v1 .
docker run -d --name flask1 -p 5000:5000 dhiyanesh/flask-app:v1
```

Open http://localhost:5000

### Part 5 - Docker Compose

```bash
cd part5
cp .env.example .env
```

Update the database credentials in `.env`, then run:

```bash
docker compose up -d --build
```

Open the application:

- Flask: http://localhost:5000
- Adminer: http://localhost:8084

To check running containers:

```bash
docker compose ps
```

To stop the application:

```bash
docker compose down
```

To remove the database volume as well:

```bash
docker compose down -v
```

## Requirements

- Ubuntu
- Docker Engine
- Docker Compose

## What I Learned

I learned how to create Docker images, run containers, use volumes, connect containers through networks and manage multiple services using Docker Compose.
