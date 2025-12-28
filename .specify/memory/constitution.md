<!--
Sync Impact Report:
- Version change: N/A → 1.0.0 (initial version)
- List of modified principles: N/A (initial creation)
- Added sections: All sections (initial creation)
- Removed sections: N/A
- Templates requiring updates: N/A (templates are generic and work with new constitution)
- Follow-up TODOs: None
-->
# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (SDD)
All code MUST be generated exclusively from written specifications using Claude Code and Spec-Kit Plus. Rules: Every feature MUST have an approved specification before implementation; Specifications MUST be written in Markdown and stored under spec.md; Claude Code MUST be the sole author of implementation code; Manual code writing is strictly prohibited; If generated output is incorrect, the specification MUST be refined, not the code; Direct code edits are permitted only for critical production bugs, with documented justification. Rationale: This hackathon teaches Architecture of Intelligence. Humans define intent; AI generates execution. Specs ensure reproducibility, traceability, and AI-native workflows.

### II. Clean Code & Readability
All generated code MUST adhere to clean-code standards suitable for long-term evolution. Rules: Python code MUST follow PEP 8; Type hints are REQUIRED for all parameters and return values; All public functions, classes, and modules MUST have docstrings; Names MUST be descriptive and intention-revealing; Maximum line length: 100 characters; Imports MUST be grouped: standard library → third-party → local; No dead code, commented-out logic, or unused imports. Rationale: Clean code minimizes cognitive load, enables high-quality AI regeneration, and supports refactoring across all five phases.

### III. Test-First Development (TDD)
Test-Driven Development is NON-NEGOTIABLE. All functionality MUST follow the Red → Green → Refactor cycle. Rules: Tests MUST be written before implementation; Tests MUST fail initially (Red); Implementation MUST be minimal to pass tests (Green); Refactoring MUST preserve passing tests; Test coverage MUST include: Business logic, Edge cases, Error conditions; pytest MUST be used as the testing framework. Rationale: TDD provides executable documentation, enables fearless refactoring, and ensures correctness as the system grows in complexity.

### IV. Single Responsibility & Separation of Concerns
Each module, class, and function MUST have one clear responsibility. Rules: Concerns MUST be separated: Models → data structures, Managers/Services → business logic, UI/API → presentation and interaction; Functions SHOULD do one thing well; Classes SHOULD have one reason to change; Avoid mixing I/O with business logic; Stateless design is preferred where applicable. Rationale: Single responsibility enables independent testing, clearer specs, easier AI generation, and smooth transitions from monolith to distributed systems.

### V. Evolutionary Architecture
Architecture MUST support future phases while implementing only current requirements. Rules: Phase I uses in-memory storage, but storage MUST be abstracted; Business logic MUST NOT depend on storage implementation; Avoid premature optimization; Follow YAGNI while maintaining clean architectural boundaries; Significant architectural decisions MUST be documented via ADRs. Rationale: The project evolves through CLI, Web, AI, Kubernetes, and Cloud. Architecture must enable change without rewrites.

### VI. User Experience First
All user-facing interfaces MUST prioritize clarity, feedback, and intuitive interaction. Rules: Prompts MUST clearly indicate expected input; Error messages MUST explain the issue and corrective action; Menus MUST be numbered and consistently ordered; Destructive actions MUST require confirmation; Success and failure MUST be explicitly acknowledged; Input validation MUST provide specific feedback. Rationale: Strong UX discipline in early phases ensures consistency as the system evolves into an AI chatbot and distributed platform.

## Technology Stack (By Phase)
Phase I: Python 3.13+, UV package manager, pytest, In-memory storage, Console UI, Claude Code + Spec-Kit Plus. Phase II: Next.js 16+ (App Router), FastAPI, SQLModel, Neon Serverless PostgreSQL, Better Auth (JWT-based auth). Phase III: OpenAI ChatKit, OpenAI Agents SDK, Official MCP SDK, Stateless FastAPI backend, Persistent conversation storage. Phase IV: Docker, Minikube, Helm, kubectl-ai, kagent, Local Kubernetes deployment. Phase V: Kafka (Redpanda Cloud recommended), Dapr (Pub/Sub, State, Bindings, Secrets), DigitalOcean DOKS / GKE / AKS, CI/CD with GitHub Actions, Monitoring & logging.

## Spec-Driven Workflow (Mandatory)
All work MUST follow this lifecycle: Constitution – /sp.constitution, Specify – /sp.specify (feature specs), Clarify – /sp.clarify (resolve ambiguity), Plan – /sp.plan, Tasks – /sp.tasks, Implement – /sp.implement (TDD enforced), ADR – /sp.adr (architectural decisions), PHR – /sp.phr (prompt history record). Quality Gates: Spec approval required before implementation, All tests MUST pass, PHR required for significant interactions.

## Governance
This Constitution is the highest authority in the project. Amendment Process: Propose change with rationale, Document impact on existing specs/code, Update version using semantic versioning: MAJOR – breaking principle change, MINOR – new principle or section, PATCH – clarification or typo. Update dependent templates if required. Compliance: All reviews MUST verify Constitution compliance, Violations MUST be documented and justified, Any complexity beyond these principles requires explicit approval. Final Mandate: You are required to complete all 5 Phases of the Evolution of Todo project using: Claude Code, Spec-Kit Plus, Strict Spec-Driven Developments, Humans define intent and architecture. AI generates implementation and tests.

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28