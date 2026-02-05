# E-commerce application (Angular + Python)

This repository contains a minimal full-stack e-commerce sample:

- **Frontend:** Angular standalone app (`frontend/`)
- **Backend:** FastAPI + SQLAlchemy (`backend/`)
- **Database:** SQLite (`backend/ecommerce.db` created at runtime)

## Features

- Product listing
- Add-to-cart flow
- Order checkout with customer details
- Order persistence in database

## Run backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API base URL: `http://127.0.0.1:8000`

## Run frontend

```bash
cd frontend
npm install
npm start
```

Frontend URL: `http://localhost:4200`

## API endpoints

- `GET /health`
- `GET /products`
- `POST /orders`
