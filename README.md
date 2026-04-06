# Tic Tac Toe

A browser-based Tic Tac Toe game with a FastAPI backend and SQLite database.

## Requirements

- Python 3.14+

## Setup

**1. Create and activate a virtual environment**

```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

**2. Install dependencies**

```bash
pip install "fastapi[standard]" sqlalchemy alembic pydantic python-dotenv
```

**3. Configure environment variables**

Create a `.env` file in the project root:

```
DATABASE_URL=sqlite:///./game.db
SECRET_TOKEN=SomeToken
```

> The frontend has `SomeToken` hardcoded. If you change the token here, update it in `index.html` as well.

**4. Run database migrations**

```bash
alembic upgrade head
```

## Running the App

**Start the backend server:**

```bash
fastapi dev main.py
```

The API will be available at `http://127.0.0.1:8000`.

**Open the frontend:**

Open `index.html` directly in your browser.

## API Endpoints

All endpoints require the `Authorization: Bearer <token>` header (token from `.env`).

| Method | Endpoint       | Description       |
| ------ | -------------- | ----------------- |
| POST   | `/boards/`     | Create a new game |
| GET    | `/boards/`     | List all games    |
| GET    | `/boards/{id}` | Get a game by ID  |
| PUT    | `/boards/{id}` | Make a move       |
| DELETE | `/boards/{id}` | Delete a game     |

Interactive API docs are available at `http://127.0.0.1:8000/docs`.
