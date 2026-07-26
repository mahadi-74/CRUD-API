# CRUD API

A simple to-do list API built with Python and FastAPI. It manages tasks entirely in-memory and supports full CRUD operations.

## Installation & Run

1. Install dependencies:
   ```bash
   pip install fastapi uvicorn pydantic
   ```
2. Run the server:
   ```bash
   uvicorn main:app --reload
   ```
   The API will be available at `http://localhost:8000`.

## Endpoints

| Operation | HTTP Method | Endpoint | Meaning |
|---|---|---|---|
| Read All | GET | `/tasks` | List all tasks. Supports filtering `?done=true` and search `?search=milk`. |
| Read One | GET | `/tasks/{id}` | Get a single task by ID. |
| Create | POST | `/tasks` | Add a new task. |
| Update | PUT | `/tasks/{id}` | Update task title and/or done status. |
| Delete | DELETE | `/tasks/{id}` | Remove a task. |
| Stats | GET | `/stats` | View task statistics. |
| Reset | POST | `/reset` | Reset tasks to the initial 3 examples. |

## Example Request

```bash
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'
```
**Output:**
```
HTTP/1.1 201 Created
server: uvicorn
content-length: 42
content-type: application/json

{"id":4,"title":"Buy milk","done":false}
```

## Swagger UI Screenshot

> [!NOTE]
> *Placeholder for Swagger UI Screenshot. Please navigate to `http://localhost:8000/docs` in your browser and take a screenshot to place here.*

## The Mortality Experiment

When you create a few tasks and then restart the server, the new tasks disappear, and a `GET /tasks` request will only show the initial 3 example tasks again. This happens because the data is stored "in-memory" (in a Python list variable), which is destroyed and recreated every time the application stops and starts. This demonstrates why databases are needed for persistent storage.

## AI vs Me (Stage 7)

**Prompt given to AI:**
> "Please build a CRUD API for a to-do list using Python and FastAPI. The API must manage tasks entirely in memory (a list of dictionaries) and start with 3 example tasks (id, title, done). It must implement the 4 CRUD operations on the /tasks endpoint: GET /tasks (all tasks), GET /tasks/{id} (single task, 404 if not found), POST /tasks (create task, 201 status, return 400 with JSON error message if 'title' is missing or empty), PUT /tasks/{id} (replace title/done, 404 if not found, 400 if empty/invalid body), and DELETE /tasks/{id} (remove task, return 204 status, 404 if not found). Also include a GET / and GET /health endpoint."

**Differences found:**
1. **Status Code on Delete:** The AI returned a 200 OK with a JSON message `{"message": "Deleted"}` instead of the requested `204 No Content`.
2. **Missing Input Validation on PUT:** The AI completely ignored the instruction to validate for an empty/invalid body on the `PUT` request (it did not check if the body was empty before updating).
3. **Missing Metadata and Swagger Docs:** The AI didn't add docstrings to the endpoints, nor did it add the API title or version to the `FastAPI()` instantiation, which makes the Swagger UI less polished compared to my version.
4. **Better Pydantic Usage:** The AI used a `Task` Pydantic model for the `tasks` in-memory list (using `BaseModel` instead of dicts), which is a better typed approach than my list of dictionaries, although it complicated the `update_task` route.
