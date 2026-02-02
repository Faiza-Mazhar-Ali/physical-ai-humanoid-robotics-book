# Physical AI & Humanoid Robotics Book with RAG Chatbot

This project implements a Docusaurus-based technical course book on "Physical AI and Humanoid Robotics" with an embedded RAG (Retrieval-Augmented Generation) chatbot. The solution includes a web-based book deployed on GitHub Pages with an AI assistant backend that answers questions strictly from the book content.

## Features

- Comprehensive book on Physical AI and Humanoid Robotics
- Embedded RAG chatbot that answers questions based only on book content
- Two query modes:
  - Global semantic search across the entire book
  - Selected-text-only answering mode
- AI assistant refuses to answer when context is insufficient
- Beginner-friendly explanations with practical examples

## Architecture

The system has a separated frontend and backend architecture:

- **Frontend**: Docusaurus-based documentation site
- **Backend**: FastAPI-based RAG system
- **Vector Database**: Qdrant Cloud for semantic search
- **Metadata Database**: Neon Serverless Postgres

## Getting Started

### Frontend (Docusaurus Book)

1. Navigate to the `my-docusaurus` directory
2. Install dependencies: `npm install`
3. Start the development server: `npm start`

### Backend (RAG Chatbot)

1. Navigate to the `backend` directory
2. Set up a Python virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Set up environment variables (see `.env.example`)
5. Run the server: `python -m uvicorn src.main:app --reload`

## Project Structure

```
├── backend/                 # FastAPI backend for RAG chatbot
│   ├── src/
│   │   ├── models/         # Data models
│   │   ├── services/       # Business logic
│   │   └── api/            # API endpoints
│   ├── requirements.txt
│   └── tests/
├── my-docusaurus/          # Docusaurus documentation site
│   ├── docs/              # Book content
│   ├── src/               # Custom components
│   ├── static/            # Static assets
│   ├── docusaurus.config.js
│   └── sidebars.js
├── scripts/
│   └── deployment/        # Deployment scripts
└── specs/                 # Specification files
    └── 001-physical-ai-robotics-book/
```

## Development

This project follows the Spec-Kit Plus methodology with specifications in the `specs/` directory. All development should be traceable back to the specifications and the project constitution.

## Deployment

- The frontend is deployed to GitHub Pages
- The backend is deployed to a cloud platform supporting Python/ASGI applications

## Contributing

Please follow the specifications in the `specs/` directory when contributing to this project. All features should be defined in specifications before implementation."# physical-ai-humanoid-robotics-book" 
"# hackathon-1-physical-ai---humanoid-robotics-book" 
"# physical-ai-humanoid-robotics-book" 
