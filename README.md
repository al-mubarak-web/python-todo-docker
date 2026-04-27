# Python Todo App — Docker Compose

A simple Python Flask Todo web application containerized with Docker Compose.

## Features
- Add a new task
- View all tasks
- Delete a task
- Mark task as completed

## Project Structure
```
python-todo-app/
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .gitignore
```

## Run with Docker Compose

```bash
docker compose up --build
```

Then open: [http://localhost:5000](http://localhost:5000)

## Run locally (without Docker)

```bash
pip install -r requirements.txt
python app.py
```

## Useful Commands

```bash
# Run in background
docker compose up -d --build

# View logs
docker compose logs -f

# Stop
docker compose down

# See running containers
docker ps
```

## GitHub Upload

```bash
git init
git add .
git commit -m "Initial commit - Python Todo App with Docker Compose"
git branch -M main
git remote add origin https://github.com/<your-username>/python-todo-docker.git
git push -u origin main
```
