

uvicorn demo:app --reload

Explanation:
- main – Python filename (main.py).
- app – FastAPI application object.
- --reload – automatically restarts the server when code changes.


Your API runs at:

http://127.0.0.1:8000

database.py models.py schemas.py crud.py .env requirements.txt


- models.py: describes how data is stored in PostgreSQL.
- schemas.py: describes what data the API accepts and returns.