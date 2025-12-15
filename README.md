# Todo Manager API Project

This is a **Django REST Framework** application demonstrating various concepts including Async Views, Logging with Request IDs, Dependency Injection, and different types of View implementations.

## Features

*   **REST API**: Full CRUD operations for managing Todos.
*   **Async Support**: Example of an asynchronous API endpoint.
*   **Logging**: Structured logging with unique Request IDs for tracing.
*   **Filtering & Pagination**: Built-in support for filtering lists and paginating results.
*   **Educational Code**: Explicit examples of how to write Views using different levels of abstraction (APIView, Mixins, Generics, ViewSets).

## Project Structure

*   `todo_project/`: Main Django project configuration.
    *   `settings.py`: Application configuration (Apps, DB, Logging, DRF settings).
    *   `urls.py`: Main URL routing.
*   `todos/`: The Todo application.
    *   `models.py`: Database schema (`Todo`).
    *   `services.py`: Business logic layer (Service Pattern / IoC).
    *   `views.py`: Main API implementation using `ModelViewSet` and `AsyncLogView`.
    *   `views_educational.py`: Examples of `APIView`, `GenericAPIView`, and `Mixins`.
    *   `serializers.py`: Data conversion between Models and JSON.

## Key Concepts Explained

### 1. REST Terminology
*   **Resource**: The object being manipulated (e.g., a `Todo` item).
*   **Endpoint**: The URL where the resource is accessed (e.g., `/api/v1/todos/`).
*   **HTTP Methods**:
    *   `GET`: Retrieve data.
    *   `POST`: Create new data.
    *   `PUT/PATCH`: Update data.
    *   `DELETE`: Remove data.

### 2. View Abstractions in DRF
This project demonstrates the hierarchy of DRF views in `todos/views_educational.py`:

1.  **APIView** (`TodoManualView`): The base class. You manually handle `get`, `post` and return `Response`.
2.  **Mixins + GenericAPIView** (`TodoMixinView`): Uses building blocks (`ListModelMixin`, `CreateModelMixin`) to reduce boilerplate.
3.  **Generics** (`TodoGenericView`): Pre-built combinations (e.g., `ListCreateAPIView`).
4.  **ViewSets** (`TodoViewSet` in `views.py`): The highest abstraction. Handles all actions (`list`, `create`, etc.) and automatically routes URLs.

### 3. Dependency Injection (IoC)
In `todos/services.py`, we define a `TodoService`.
In `todos/views.py`, the `TodoViewSet` delegates the creation logic to this service. This "Inversion of Control" means the View doesn't own the business logic; it depends on a Service to do it.

### 4. Async Views
See `AsyncLogView` in `todos/views.py`. It uses `async def` and `await` to perform non-blocking operations.

### 5. Request ID Logging
We use `django-log-request-id`.
*   Middleware adds a unique ID to every request.
*   Logging configuration in `settings.py` ensures this ID is printed in every log message, allowing you to trace a specific user request through the system.

## How to Run

1.  **Install Dependencies**:
    ```bash
    pip install .
    # OR
    pip install -r requirements.txt
    ```

2.  **Run Migrations**:
    ```bash
    python manage.py migrate
    ```

3.  **Start Server**:
    ```bash
    python manage.py runserver
    ```

4.  **Access API**:
    *   Main API: `http://127.0.0.1:8000/api/v1/todos/`
    *   Async Endpoint: `http://127.0.0.1:8000/api/v1/async-log/`
    *   Educational Endpoints:
        *   `http://127.0.0.1:8000/api/v1/manual-todos/`
        *   `http://127.0.0.1:8000/api/v1/mixin-todos/`
