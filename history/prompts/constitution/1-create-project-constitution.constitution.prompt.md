---
id: 1
title: Create project constitution for AI-Spec–Driven Technical Book
stage: constitution
date: 2026-01-04
surface: agent
model: gpt-4
feature: none
branch: main
user: Ali
command: /sp.constitution
labels: ["constitution", "spec-first", "rag-chatbot"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/spec-template.md
 - .specify/templates/tasks-template.md
tests:
 - none
---

## Prompt

```
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution /sp.constitution

Project: AI-Spec–Driven Technical Book with Embedded RAG Chatbot

Goal:
Build a Docusaurus-based technical book using Spec-Kit Plus and Claude Code, deploy it on
GitHub Pages, and embed a RAG chatbot that answers questions strictly from the book content,
including user-selected text–only mode.

Core Principles:
- Spec-first, no speculative implementation
- Technical accuracy, no hallucinated APIs
- Clear, beginner-friendly explanations
- Modular, reproducible, production-grade code

Book Standards:
- Written in Markdown/MDX using Docusaurus
- Structured chapters with explanations, examples, and diagrams
- Original content only; no plagiarism
- Correct, runnable, well-commented code

AI & Spec Standards:
- All features defined via Spec-Kit Plus specs
- Claude Code follows specs exactly
- Each spec includes purpose, I/O, constraints, acceptance criteria

RAG Chatbot Standards:
- OpenAI Agents / ChatKit SDKs
- FastAPI backend
- Qdrant Cloud (Free Tier) for vectors
- Neon Serverless Postgres for metadata
- Semantic search + selected-text–only answering
- Refuse answers when context is insufficient

Constraints:
- GitHub Pages deployment
- Free-tier friendly architecture
- No hardcoded secrets
- Documented environment variables

Success Criteria:
- Book builds and deploys correctly
- RAG chatbot answers accurately from content only
- Selected-text mode works correctly
- Specs fully implemented and reproducible

## Response snapshot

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

## Outcome

- ✅ Impact: Created initial project constitution with all specified principles
- 🧪 Tests: No tests required for this task
- 📁 Files: Updated .specify/memory/constitution.md and related templates
- 🔁 Next prompts: Build specification based on updated constitution
- 🧠 Reflection: Constitution provides clear governance framework for project

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A