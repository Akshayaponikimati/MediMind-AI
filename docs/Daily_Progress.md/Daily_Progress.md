# Daily Progress

## Day 1

Completed:
- Installed Python
- Installed Git
- Installed VS Code
- Installed Extensions

Time Spent:
2 Hours

Problems Faced:
None

Next Goal:
Create Backend

# Day 3

## Completed
- Created Python virtual environment
- Installed FastAPI
- Installed Uvicorn
- Created first FastAPI application
- Tested API using Swagger UI

## Learning
- Learned how FastAPI works
- Learned about REST APIs
- Learned how Swagger UI automatically documents APIs

## Status
Day 3 Completed Successfully ✅

## Day 9 – Reminder History Tracking

**Work Completed:**

1. Created the `ReminderHistory` database model.
2. Added `ReminderHistoryResponse` schema.
3. Implemented CRUD functions to create and retrieve reminder history.
4. Created the History API router.
5. Implemented `GET /history/` endpoint.
6. Integrated reminder history tracking with the automatic scheduler.
7. Stored medicine name, dosage, reminder time, trigger timestamp, and status.

**Testing Performed:**

- Verified `GET /history/` initially returned an empty list.
- Created temporary test medicines.
- Successfully tested automatic voice reminders.
- Verified that three reminder history records were generated.
- Deleted temporary test medicines.
- Confirmed that history records remained after medicine deletion.
- Verified that original medicine records were preserved.

**Result:** Day 9 completed successfully.

## Day 10 – AI Medicine Chatbot Integration

**Completed Tasks:**
- Integrated Groq API into the MediMind-AI backend.
- Created `chatbot.py` inside `app/routers/`.
- Configured the Groq API key using environment variables and `.env`.
- Integrated the `openai/gpt-oss-120b` model.
- Registered the chatbot router in `main.py`.
- Created the POST `/chatbot/` endpoint.
- Tested the chatbot with multiple medicine and general health questions.
- Verified successful HTTP 200 responses.

**Outcome:** AI Medicine Chatbot successfully integrated and tested.

**Technologies Used:** Python, FastAPI, Groq API, Pydantic, python-dotenv.