# Research Findings: Physical AI & Humanoid Robotics Book with RAG Chatbot

## Overview
This document captures research findings and decisions made during the planning phase for the Physical AI & Humanoid Robotics book with RAG chatbot.

## Technology Stack Decisions

### Docusaurus for Documentation
- **Decision**: Use Docusaurus as the documentation framework
- **Rationale**: Docusaurus is a modern static site generator optimized for documentation. It supports MDX (Markdown + React), versioned docs, and has excellent search capabilities. It's well-suited for technical content and educational materials.
- **Alternatives considered**: 
  - GitBook: More limited customization options
  - Hugo: Requires more complex templating
  - Sphinx: More complex setup for non-Python projects

### FastAPI for Backend
- **Decision**: Use FastAPI for the RAG chatbot backend
- **Rationale**: FastAPI provides high performance, automatic API documentation (Swagger/OpenAPI), and excellent support for async operations. It has built-in support for Pydantic models which helps with data validation.
- **Alternatives considered**:
  - Flask: Less performant, more manual setup for documentation
  - Django: Overkill for this use case, heavier framework
  - Express.js: Would introduce inconsistency with Python-based RAG tools

### Qdrant for Vector Database
- **Decision**: Use Qdrant Cloud (Free Tier) for vector storage and semantic search
- **Rationale**: Qdrant is specifically designed for vector search, offers good performance, and has a free tier suitable for this project. It has good Python client libraries and supports metadata filtering.
- **Alternatives considered**:
  - Pinecone: More expensive, less control over data
  - Weaviate: Good alternative but Qdrant has simpler setup for this use case
  - Chroma: Self-hosted option but requires more infrastructure management

### Neon Serverless Postgres for Metadata
- **Decision**: Use Neon Serverless Postgres for metadata storage
- **Rationale**: Neon offers serverless Postgres with auto-scaling, built-in branching, and a generous free tier. It's compatible with standard Postgres tools and provides good performance for metadata operations.
- **Alternatives considered**:
  - Supabase: More features but potentially more complex than needed
  - AWS RDS: More expensive, requires more management
  - SQLite: Less scalable, not ideal for concurrent access

## Architecture Patterns

### RAG Implementation
- **Decision**: Implement a Retrieval-Augmented Generation (RAG) system with semantic search
- **Rationale**: RAG allows the AI assistant to provide accurate answers based on the book content without hallucinating information. Semantic search ensures relevant content is retrieved based on meaning rather than just keyword matching.
- **Implementation approach**: 
  - Chunk book content into semantic segments
  - Generate embeddings for each chunk using an appropriate model
  - Store embeddings in Qdrant with metadata
  - On query, embed the question, search for relevant chunks, and provide context to the LLM

### Selected-Text Answering Mode
- **Decision**: Implement a selected-text-only answering mode
- **Rationale**: This ensures strict adherence to the book content and prevents the AI from using broader context that might not be in the book.
- **Implementation approach**:
  - Allow users to select text in the book interface
  - Send only the selected text as context to the LLM
  - Configure the LLM to respond only based on the provided context

## Content Structure

### Book Outline
Based on the specification, the book will be organized into the following chapters:

1. Physical AI fundamentals
2. Humanoid robot architecture
3. Sensors, actuators, and control systems
4. Perception (vision, audio, proprioception)
5. Motion planning and locomotion
6. Human–robot interaction
7. AI agents for embodied systems
8. Safety, ethics, and real-world deployment

### Content Format
- Each chapter will follow the specification requirements:
  - Learning objectives
  - Clear conceptual explanation
  - System architecture or workflow diagrams
  - Practical examples (code or pseudo-code)

## Deployment Strategy

### GitHub Pages for Frontend
- **Decision**: Deploy the Docusaurus site to GitHub Pages
- **Rationale**: GitHub Pages provides free hosting, integrates well with GitHub workflows, and offers good performance for static content.
- **Implementation**: Use GitHub Actions to automate deployment on changes to the main branch

### Backend Hosting
- **Decision**: Deploy the FastAPI backend to a cloud platform (e.g., Render, Railway, or AWS)
- **Rationale**: The backend requires server-side processing and cannot be hosted on GitHub Pages
- **Considerations**: Need to ensure the hosting solution supports the required dependencies and has good integration with the vector database

## Security and Configuration

### Environment Variables
- **Decision**: Use environment variables for all configuration
- **Rationale**: This ensures no hardcoded secrets and allows for different configurations across environments
- **Implementation**: Use a settings management library (e.g., pydantic's BaseSettings) to handle environment variables securely

### API Security
- **Decision**: Implement rate limiting and API key validation
- **Rationale**: Protect the backend from abuse and monitor usage
- **Implementation**: Use FastAPI middleware for rate limiting and API key validation