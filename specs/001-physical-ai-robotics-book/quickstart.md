# Quickstart Guide: Physical AI & Humanoid Robotics Book with RAG Chatbot

## Overview
This guide provides a quick introduction to setting up and using the Physical AI & Humanoid Robotics book with RAG chatbot system.

## Prerequisites
- Node.js (v16 or higher)
- Python (v3.11 or higher)
- Git
- Access to Qdrant Cloud (Free Tier)
- Access to Neon Serverless Postgres

## Setting Up the Frontend (Docusaurus Book)

### 1. Clone the Repository
```bash
git clone <repository-url>
cd my-docusaurus
```

### 2. Install Dependencies
```bash
npm install
```

### 3. Configure Environment
Create a `.env` file in the root of the `my-docusaurus` directory:
```env
REACT_APP_API_BASE_URL=https://api.physical-ai-book.com
REACT_APP_API_KEY=your_api_key_here
```

### 4. Run the Development Server
```bash
npm start
```
The book will be available at `http://localhost:3000`.

## Setting Up the Backend (RAG Chatbot)

### 1. Navigate to Backend Directory
```bash
cd backend
```

### 2. Set Up Python Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the `backend` directory:
```env
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key
NEON_DB_URL=your_neon_db_url
OPENAI_API_KEY=your_openai_api_key
API_KEY=your_service_api_key
DEBUG=false
```

### 4. Run the Backend Server
```bash
python src/main.py
```
The API will be available at `http://localhost:8000`.

## Using the RAG Chatbot

### 1. Global Semantic Search
To ask a question about the entire book content:

```bash
curl -X POST https://api.physical-ai-book.com/api/v1/query/global \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your_api_key" \
  -d '{
    "query": "Explain the fundamentals of Physical AI"
  }'
```

### 2. Selected-Text Answering
To ask a question about specific selected text:

```bash
curl -X POST https://api.physical-ai-book.com/api/v1/query/selected-text \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your_api_key" \
  -d '{
    "query": "What does this text mean?",
    "selected_text": "Physical AI combines principles of artificial intelligence with physical systems..."
  }'
```

## Content Management

### Adding New Chapters
1. Create a new markdown file in the `my-docusaurus/docs/` directory
2. Follow the required format with learning objectives, explanations, and examples
3. Update `sidebars.js` to include the new chapter in the navigation
4. Run `npm run build` to verify the build succeeds

### Updating Vector Index
When content is updated, refresh the vector index:

```bash
cd backend
source venv/bin/activate
python -m src.scripts.update_embeddings
```

## Deployment

### Deploying the Frontend
The frontend is deployed to GitHub Pages:

1. Update the `baseUrl` in `docusaurus.config.js` if needed
2. Run the deployment script:
```bash
GIT_USER=<Your GitHub username> npm run deploy
```

### Deploying the Backend
The backend can be deployed to platforms like Render, Railway, or AWS:

1. Set up environment variables on your hosting platform
2. Deploy the application using the platform's deployment process
3. Ensure the backend is accessible at the URL configured in the frontend

## Troubleshooting

### Common Issues

1. **API requests failing**: Verify that your API key is correct and that the backend is running
2. **Slow responses**: Check that your Qdrant and Neon connections are working properly
3. **Content not appearing**: Ensure the content follows the required format and is properly linked in sidebars

### Getting Help
- Check the API documentation at `/api/v1/docs`
- Review the logs in your deployment platform
- Verify all environment variables are set correctly