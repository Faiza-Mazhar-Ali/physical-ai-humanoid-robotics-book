<!-- SYNC IMPACT REPORT
Version change: N/A → 1.0.0
Modified principles: N/A (new constitution)
Added sections: All principles and sections are new
Removed sections: N/A
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->

# AI-Spec–Driven Technical Book with Embedded RAG Chatbot Constitution

## Core Principles

### Spec-first, no speculative implementation
All features must be defined via Spec-Kit Plus specs before any implementation begins. No code should be written without a corresponding specification that clearly defines purpose, inputs, outputs, constraints, and acceptance criteria.

### Technical accuracy, no hallucinated APIs
All technical content, code examples, and API references must be accurate and based on real implementations. No fabricated or hypothetical APIs should be presented as real.

### Clear, beginner-friendly explanations
All content must be written with clarity and accessibility in mind, ensuring beginners can understand complex concepts. Use analogies, examples, and step-by-step explanations where appropriate.

### Modular, reproducible, production-grade code
All code examples must be modular, well-structured, and suitable for production use. Code should be reproducible in different environments and follow best practices.

### Written in Markdown/MDX using Docusaurus
All book content must be authored in Markdown or MDX format using the Docusaurus framework. This ensures consistency and proper integration with the documentation system.

### Original content only; no plagiarism
All content, code, and examples must be original work. No copyrighted material should be reproduced without proper attribution or permission.

## AI & Spec Standards

Claude Code follows specs exactly. Each spec includes purpose, I/O, constraints, acceptance criteria. OpenAI Agents / ChatKit SDKs for RAG chatbot. FastAPI backend. Qdrant Cloud (Free Tier) for vectors. Neon Serverless Postgres for metadata.

## RAG Chatbot Standards

Semantic search + selected-text–only answering. Refuse answers when context is insufficient. No hardcoded secrets. Documented environment variables.

## Governance

All features defined via Spec-Kit Plus specs. GitHub Pages deployment. Free-tier friendly architecture. Book builds and deploys correctly. RAG chatbot answers accurately from content only. Selected-text mode works correctly. Specs fully implemented and reproducible.

**Version**: 1.0.0 | **Ratified**: 2026-01-04 | **Last Amended**: 2026-01-04