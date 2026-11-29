# Task Management REST API

A backend application for managing tasks through a REST API, built with Python, FastAPI and PostgreSQL. The application supports creating, retrieving, updating and deleting tasks, with database operations handled through SQLAlchemy.
<br>
<br>

## Overview

This project is a task management API that provides a set of endpoints for managing to-do items. It allows users to create tasks, retrieve tasks, update task details and delete tasks.

The application uses FastAPI to handle HTTP requests and PostgreSQL to store task records. SQLAlchemy ORM manages database interactions, while Pydantic schemas validate incoming data and define the structure of API responses.

The API can be explored and tested locally through FastAPI's automatically generated Swagger UI documentation.
<br>
<br>

## Features

- **Create tasks:** Add new tasks with a title.
- **Retrieve tasks:** View all tasks or retrieve a specific task by its ID.
- **Update tasks:** Modify task details using partial updates, without having to submit every field.
- **Track completion:** Maintain a completion status for each task.
- **Delete tasks:** Remove tasks from the database.
- **Input validation:** Use Pydantic schemas to validate incoming request data.
- **Database integration:** Store and retrieve task records using PostgreSQL and SQLAlchemy.
- **Error handling:** Return appropriate HTTP status codes and error messages for unsuccessful requests.
- **Interactive API documentation:** Explore and test endpoints through Swagger UI.
<br>
<br>

## API Demo

The following screenshots demonstrate the application and its API functionality.

### Swagger UI – API Documentation

![Swagger UI](demo/swagger-ui.png)

### Retrieving all tasks

![Retrieve Tasks API](demo/get-all-tasks-api.gif)

![Retrieve Tasks Result](demo/get-all-tasks-api.png)

![Retrieve Tasks DB](demo/get-all-tasks-db.png)

### Retrieving a task

![Retrieve Task API](demo/get-task-api.gif)

![Retrieve Task Result](demo/get-task-api.png)

### Creating a task

![Create Task API](demo/create-task-api.gif)

![Create Task Result](demo/create-task-api.png)

![Create Task DB](demo/create-task-db.png)

### Updating a task

![Update Task API](demo/update-task-api.gif)

![Update Task Result](demo/update-task-api-1.png)

![Update Task Result](demo/update-task-api-2.png)

![Update Task DB](demo/update-task-db.png)

### Deleting a Task

![Delete Task API](demo/delete-task-api.gif)

![Delete Task Result](demo/delete-task-api.png)

![Delete Task DB](demo/delete-task-db.png)
<br>
<br>

## Technologies Used

- Python as primary programming language.
- FastAPI for building the REST API endpoints.
- PostgreSQL for the relational database storing tasks.
- SQLAlchemy ORM for database operations.
- Pydantic for request validation and response schemas.
- Uvicorn for ASGI server for running the application.
<br>
<br>

## Main Files and Modules

`main.py`

Initializes the FastAPI application, creates the database tables and registers the API router.

`database.py`

Configures the SQLAlchemy engine and session factory, and provides a database session dependency for API requests.

`models.py`

Defines the SQLAlchemy Todo model, including its database columns and data types.

`schemas.py`

Defines Pydantic schemas for validating task creation and update requests and structuring API responses.

`crud.py`

Contains the database operations for creating, retrieving, updating and deleting tasks.

`routers/todos.py`

Defines the API endpoints and connects incoming HTTP requests to the corresponding CRUD operations. 
<br>
<br>

## Database Design

The application uses PostgreSQL to store task records in a table named `todo`. Each task contains the following fields:

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Unique identifier for each task and primary key. |
| title | String | Description or title of the task. |
| is_completed | Boolean | Indicates whether the task has been completed. Defaults to false. |
| created_at | DateTime | Records when the task was created. |

<br>
<br>

## API Endpoints

The API uses the `/todos` route prefix for task-related operations.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/todos/` | Creates a new task. |
| GET | `/todos/` | Retrieves all tasks. |
| GET | `/todos/{todo_id}` | Retrieves a task by its ID. |
| PATCH | `/todos/{todo_id}` | Updates selected fields of an existing task. |
| DELETE | `/todos/{todo_id}` | Deletes a task by its ID. |

### Example Request

**Create a task**

`POST /todos/`

Request body:

```json
{
  "title": "Upload README"
}
```

Example response:

```json
{
  "id": 1,
  "title": "Upload README",
  "is_completed": false,
  "created_at": "2026-11-25T21:00:00"
}
```
<br>
<br>

## Installation and Setup

Follow these steps to run the application locally.

### Prerequisites
- Python 3.10 or later
- PostgreSQL installed and running
- A PostgreSQL database created for the application
- Git installed
- A code editor such as Visual Studio Code

### 1. Clone the repository

```bash
git clone https://github.com/fathimadeenaz/fastapi-todo.git
```

### 2. Navigate into the project directory and create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root directory and add your PostgreSQL connection details:

```env
DATABASE_URL=postgresql://<your-username>:<your-password>@localhost:5432/<database-name>
```

Replace the placeholders with your local PostgreSQL credentials and database name.

Make sure the database already exists before starting the application.

### 6. Run the application

With the virtual environment activated, run:

```bash
uvicorn app.main:app --reload
```

Once the application is running, open:

`http://127.0.0.1:8000/docs`

From Swagger UI, you can:

- View all available API endpoints.
- Expand individual endpoints to view their request and response formats.
- Execute API requests directly from the browser.
- Inspect response data and HTTP status codes.
- Test the CRUD workflow.
<br>
<br>

## Future Improvements

Potential enhancements for future versions include:

- Implementing user authentication and user-specific task management.
- Adding pagination and filtering when retrieving tasks.
- Developing a frontend interface to interact with the API.