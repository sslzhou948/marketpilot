# MarketPilot Backend

The backend service for MarketPilot, built with **FastAPI**. It provides data aggregation, strategy execution, and AI analysis capabilities.

## Features

- **FastAPI**: High-performance, easy-to-learn, fast-to-code, ready-for-production web framework.
- **AI Integration**: Integration with LLMs for market analysis (OpenAI/Gemini compatible).
- **Data Providers**: Connectors for Alpha Vantage, AkShare, Yahoo Finance, etc.
- **Strategy Engine**: Backtesting and signal generation logic.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation

1.  **Navigate to the backend directory:**

    ```bash
    cd backend
    ```

2.  **Create a virtual environment (optional but recommended):**

    ```bash
    python -m venv venv
    # Activate on Windows
    .\venv\Scripts\activate
    # Activate on macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

## Configuration

1.  Ensure you have a `.env` file in the `backend` directory.
2.  Configure your API keys and settings in `.env`:

    ```env
    PROJECT_NAME="MarketPilot"
    API_V1_STR="/api/v1"
    BACKEND_CORS_ORIGINS=["http://localhost:3000"]
    
    # AI Provider (openai / gemini / custom)
    AI_PROVIDER="openai"
    AI_API_KEY="your_api_key_here"
    AI_MODEL="gpt-4"
    ```

## Running the Application

Start the development server with hot-reload:

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.

## API Documentation

Once the server is running, you can access the interactive API documentation:

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
