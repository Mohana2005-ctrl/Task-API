# Task Management API

A simple REST API built with FastAPI for managing tasks. This project demonstrates core backend skills including database modeling, CRUD operations, error handling, and API design.

## Features

- ✅ Create, Read, Update, Delete tasks (CRUD)
- ✅ Task priority levels (low, medium, high)
- ✅ Mark tasks as completed
- ✅ Filter tasks by status
- ✅ Automatic timestamps
- ✅ SQLite database (no setup required)
- ✅ Built-in API documentation (Swagger UI)

## Setup

### 1. Clone/Download the project
```bash
git clone <your-repo-url>
cd task-api
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the server
```bash
uvicorn main:app --reload
```

The API will be running at `http://localhost:8000`

## API Endpoints

### Create Task (POST)
```bash
curl -X POST "http://localhost:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title":"Learn Python","description":"Complete basics","priority":"high"}'
```

### Get All Tasks (GET)
```bash
curl "http://localhost:8000/tasks"
```

### Get Single Task (GET)
```bash
curl "http://localhost:8000/tasks/1"
```

### Update Task (PUT)
```bash
curl -X PUT "http://localhost:8000/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"completed":true}'
```

### Delete Task (DELETE)
```bash
curl -X DELETE "http://localhost:8000/tasks/1"
```

### Get Completed Tasks (GET)
```bash
curl "http://localhost:8000/tasks/filter/completed?completed=true"
```

## Interactive API Documentation

After running the server, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Deployment

### Deploy to Render (Free)
1. Push code to GitHub
2. Connect to Render at render.com
3. Create new Web Service
4. Build command: `pip install -r requirements.txt`
5. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

### Deploy to Railway (Free)
1. Push to GitHub
2. Connect to railway.app
3. Set start command: `uvicorn main:app --host 0.0.0.0`

## Project Structure
```
.
├── main.py           # API endpoints
├── models.py         # Database models
├── database.py       # Database config
├── requirements.txt  # Dependencies
└── README.md        # This file
```

## Tech Stack
- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **SQLite** - Database
- **Uvicorn** - ASGI server

## Future Enhancements
- User authentication
- Categories/Projects
- Due dates
- Task search and sorting
- Database pagination

---

**Ready to hire ready!** This demonstrates you understand:
- REST API design
- Database modeling
- Error handling
- Clean code structure
- Deployment
