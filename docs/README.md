# Recipe Planner

A family recipe management and meal planning application designed to make saving recipes, organizing meals, and planning weekly dinners easier.

## Overview

Recipe Planner is a web application designed to provide families with a centralized place to store recipes and organize weekly dinner plans.

The goal is to build a simple, accessible application that allows users to save recipes from websites or enter them manually, organize their recipe collections, generate weekly meal plans, and create grocery shopping lists based on planned meals.

This project is being developed incrementally, starting with the core recipe management functionality and expanding into meal planning and household collaboration.

## Project Goals

- Create a centralized family recipe library.
- Save recipes manually or import them from external websites.
- Organize recipes using categories and tags.
- Search and filter saved recipes.
- Generate weekly dinner meal plans using saved recipes.
- Allow users to customize and swap planned meals.
- Automatically generate grocery lists from selected recipes.
- Support shared access for household members.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React |
| Language | TypeScript |
| Frontend tooling | Vite |
| Backend | Python |
| API Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database migrations | Alembic |
| Database driver | Psycopg |
| Containerization | Docker / Docker Compose |
| Version Control | Git |

## Project Structure

```text
recipe-planner/
│
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routers/
│   │   ├── services/
│   │   └── main.py
│   ├── tests/
│   ├── requirements.txt
│   └── .venv/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── database/
├── docs/
├── docker-compose.yml
├── README.md
└── .gitignore
```

## Getting Started

### Prerequisites

The following software is required to run the application locally:

- Python 3.12 or newer
- Node.js 22 LTS
- npm
- Docker Desktop
- Git

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd recipe-planner
```

### 2. Start PostgreSQL

Make sure Docker Desktop is running.

Start the database container:

```bash
docker compose up -d
```

Verify the container:

```bash
docker compose ps
```

The PostgreSQL database is configured with the following local development settings:

| Setting | Value |
|---|---|
| Database | recipe_planner |
| Username | recipe_user |
| Password | local_dev_password |
| Host | localhost |
| Port | 5432 |

**Note:** These credentials are intended for local development only. Production credentials should be managed through environment variables and secure configuration.

### 3. Set Up the Backend

Navigate to the backend directory:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

- API: http://127.0.0.1:8000
- Health Check: http://127.0.0.1:8000/health
- API Documentation: http://127.0.0.1:8000/docs

### 4. Set Up the Frontend

Open a separate terminal window.

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the Vite development server:

```bash
npm run dev
```

The frontend will be available at:

http://localhost:5173

### 5. Stop the Database

When finished developing, navigate to the project root and run:

```bash
docker compose down
```

This stops the PostgreSQL container while preserving the database volume.

Avoid using `docker compose down -v` unless you intend to delete the database volume and its contents.

## Development Roadmap

Development is organized into incremental milestones.

- [x] Initialize project structure
- [x] Configure Docker and PostgreSQL
- [x] Set up Python virtual environment
- [x] Initialize FastAPI backend
- [x] Create initial API endpoints
- [x] Initialize React frontend
- [ ] Connect FastAPI to PostgreSQL
- [ ] Configure SQLAlchemy and Alembic
- [ ] Implement recipe