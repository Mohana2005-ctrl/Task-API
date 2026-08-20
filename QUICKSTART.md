# Quick Start (5 minutes)

## Step 1: Install & Setup
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Step 2: Run
```bash
uvicorn main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

## Step 3: Test the API
Open your browser and go to: **http://localhost:8000/docs**

This opens Swagger UI where you can test all endpoints without writing code.

### Or use curl in another terminal:
```bash
# Create a task
curl -X POST "http://localhost:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title":"My First Task","priority":"high"}'

# Get all tasks
curl "http://localhost:8000/tasks"
```

## Done! 🎉

You now have:
- ✅ Working REST API
- ✅ Database (SQLite)
- ✅ Full CRUD operations
- ✅ Error handling
- ✅ Interactive documentation

## Next Steps for Portfolio

1. Push to GitHub
2. Deploy to Render or Railway (free)
3. Add link in GitHub README
4. Add to your resume/portfolio

## What to Learn Next (from this project)
- How FastAPI works (watch 1 video)
- How databases work (read SQLAlchemy basics)
- REST API concepts (just terminology)
- How to deploy (follow Render guide)

Don't deep dive. Move to next project after 2 weeks.
