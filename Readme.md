# Flow Manager Service

This project implements a Flow Manager Service using FastAPI. The service allows you to define and execute task-based workflows with conditions that determine the flow's execution path.

## Features

- Define tasks and conditions in a JSON-based flow definition.
- Execute flows with sequential task execution.
- Handle success and failure conditions for tasks.
- REST API endpoints for managing and running flows.

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd delta-usecase/flow_manager
2. Create a virtual environment:
   python -m venv .venv
3. To activate virtual env: 
    .venv\Scripts\activate
4. To install dependencies: 
    pip install -r requirements.txt

Start the FastAPI server: 
uvicorn app:app --reload

Access the API documentation:

Swagger UI: http://127.0.0.1:8000/docs
Redoc: http://127.0.0.1:8000/redoc
Example API Endpoints:

Run a Flow:
Endpoint: POST /runFlow
Body: Provide a flow definition (e.g., sample_flow.json).