# Learning Journal

## Day 1

Today I officially started building my first AI project from scratch.

Initially, I was nervous because I had never built a complete project by myself.

I created the project structure, installed the required software, organized my documentation, and learned how professional software projects are planned before coding begins.

Today's Learning:
- Project planning
- Folder organization
- Documentation
- VS Code setup

Feeling:
😊 Excited to continue.

# Day 3 Learning

Today I learned how backend development starts using FastAPI.

I created my first API and understood how routes work. I also learned how Swagger UI helps in testing APIs without using external tools.

## Day 9 – What I Learned

- Learned how to create a separate database table for reminder history.
- Understood how SQLAlchemy models store historical records.
- Learned how Pydantic schemas structure API responses.
- Understood how CRUD operations create and retrieve history records.
- Learned how to integrate database operations with APScheduler.
- Understood why historical records should be preserved even when the original medicine is deleted.
- Practiced testing GET APIs using Swagger UI.

**Key Learning:** Separating reminder history from medicine records helps preserve important historical information.

## Day 10 – Learning AI Chatbot Integration

**What I Learned:**
- How to integrate an external AI API with FastAPI.
- How to use the Groq Python SDK.
- How to securely store API keys using `.env` files.
- How to create chatbot request and response schemas using Pydantic.
- How to handle API errors using HTTPException.
- How to test POST endpoints using Swagger UI.

**Challenges Faced:**
- Initially encountered a model-not-found error.
- Resolved it by switching to the supported `openai/gpt-oss-120b` model.

**Learning Outcome:** Successfully built and tested an AI-powered medicine information chatbot.