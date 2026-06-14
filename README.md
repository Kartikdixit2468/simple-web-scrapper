# Crawler API

A simple 1-route POST API built with FastAPI and `crawl4ai` to crawl and extract markdown data from URLs.

## Requirements
- Python 3.x
- Virtual Environment (`venv`)

## Installation

If not already installed, activate the virtual environment and install dependencies:
```bash
.\venv\Scripts\activate
pip install -r requirements.txt
```

## Running the Server

You can run the server easily using the starting script:
```bash
start.bat
```

Or manually using uvicorn:
```bash
.\venv\Scripts\uvicorn.exe api:app --reload
```
The API will be hosted at `http://127.0.0.1:8000`.

## API Usage

### Endpoint: `/crawl`
**Method:** POST
**Content-Type:** `application/json`

**Request Payload:**
```json
{
  "url": "https://scaler.com"
}
```

**cURL Example:**
```bash
curl -X POST http://127.0.0.1:8000/crawl -H "Content-Type: application/json" -d "{\"url\":\"https://scaler.com\"}"
```
