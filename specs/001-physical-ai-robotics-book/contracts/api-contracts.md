# API Contracts: Physical AI & Humanoid Robotics Book with RAG Chatbot

## Overview
This document defines the API contracts for the RAG chatbot backend service.

## Base URL
`https://api.physical-ai-book.com`

## Authentication
All API endpoints require an API key in the header:
- `X-API-Key`: Your API key

## Endpoints

### 1. Global Semantic Search
- **Endpoint**: `POST /api/v1/query/global`
- **Description**: Submit a query to search the entire book content using semantic search
- **Request**:
  - Headers:
    - `X-API-Key`: API key for authentication
    - `Content-Type`: `application/json`
  - Body:
    ```json
    {
      "query": "string (the user's question)",
      "max_results": "integer (optional, default: 5)",
      "min_confidence": "number (optional, default: 0.5)"
    }
    ```

- **Response**:
  - Success (200):
    ```json
    {
      "id": "string (unique response ID)",
      "query_id": "string (ID of the original query)",
      "answer": "string (the AI's answer)",
      "source_chunks": [
        {
          "id": "string (content chunk ID)",
          "chapter_id": "string (chapter ID)",
          "text": "string (the source text)",
          "similarity_score": "number (similarity to query)"
        }
      ],
      "confidence_score": "number (0-1)",
      "timestamp": "string (ISO 8601 datetime)"
    }
    ```
  - Error (400, 401, 429, 500):
    ```json
    {
      "error": {
        "code": "string",
        "message": "string"
      }
    }
    ```

### 2. Selected-Text Answering
- **Endpoint**: `POST /api/v1/query/selected-text`
- **Description**: Submit a query with specific selected text as context
- **Request**:
  - Headers:
    - `X-API-Key`: API key for authentication
    - `Content-Type`: `application/json`
  - Body:
    ```json
    {
      "query": "string (the user's question about the selected text)",
      "selected_text": "string (the text the user selected)",
      "max_results": "integer (optional, default: 5)"
    }
    ```

- **Response**:
  - Success (200):
    ```json
    {
      "id": "string (unique response ID)",
      "query_id": "string (ID of the original query)",
      "answer": "string (the AI's answer based only on selected text)",
      "source_chunks": [
        {
          "id": "string (content chunk ID)",
          "chapter_id": "string (chapter ID)",
          "text": "string (the selected text)",
          "similarity_score": "number (similarity to query)"
        }
      ],
      "confidence_score": "number (0-1)",
      "was_refused": "boolean (true if AI refused to answer due to insufficient context)",
      "timestamp": "string (ISO 8601 datetime)"
    }
    ```
  - Error (400, 401, 429, 500):
    ```json
    {
      "error": {
        "code": "string",
        "message": "string"
      }
    }
    ```

### 3. Health Check
- **Endpoint**: `GET /api/v1/health`
- **Description**: Check the health status of the API
- **Request**:
  - Headers:
    - `X-API-Key`: API key for authentication (optional for health check)
  - No body required

- **Response**:
  - Success (200):
    ```json
    {
      "status": "string (e.g., 'healthy')",
      "timestamp": "string (ISO 8601 datetime)",
      "version": "string (API version)"
    }
    ```
  - Error (500):
    ```json
    {
      "error": {
        "code": "string",
        "message": "string"
      }
    }
    ```

### 4. Get Book Chapters List
- **Endpoint**: `GET /api/v1/chapters`
- **Description**: Get a list of all book chapters
- **Request**:
  - Headers:
    - `X-API-Key`: API key for authentication
  - No body required

- **Response**:
  - Success (200):
    ```json
    {
      "chapters": [
        {
          "id": "string (chapter ID)",
          "title": "string (chapter title)",
          "slug": "string (URL-friendly identifier)",
          "description": "string (brief description)",
          "order": "integer (chapter order in the book)"
        }
      ]
    }
    ```
  - Error (401, 500):
    ```json
    {
      "error": {
        "code": "string",
        "message": "string"
      }
    }
    ```

### 5. Get Chapter Details
- **Endpoint**: `GET /api/v1/chapters/{chapter_id}`
- **Description**: Get details about a specific chapter
- **Request**:
  - Headers:
    - `X-API-Key`: API key for authentication
  - Path parameter:
    - `chapter_id`: The ID of the chapter to retrieve
  - No body required

- **Response**:
  - Success (200):
    ```json
    {
      "id": "string (chapter ID)",
      "title": "string (chapter title)",
      "slug": "string (URL-friendly identifier)",
      "content_preview": "string (first few lines of content)",
      "learning_objectives": ["string"],
      "architecture_diagrams": ["string (URLs)"],
      "practical_examples_count": "integer",
      "created_at": "string (ISO 8601 datetime)",
      "updated_at": "string (ISO 8601 datetime)"
    }
    ```
  - Error (401, 404, 500):
    ```json
    {
      "error": {
        "code": "string",
        "message": "string"
      }
    }
    ```

## Error Codes
- `400 Bad Request`: Invalid request format or parameters
- `401 Unauthorized`: Missing or invalid API key
- `404 Not Found`: Requested resource does not exist
- `429 Too Many Requests`: Rate limit exceeded
- `500 Internal Server Error`: Server-side error

## Rate Limiting
- All endpoints are rate-limited to 100 requests per minute per API key
- Exceeding the limit returns a 429 status code