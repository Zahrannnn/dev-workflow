# System Design Document — {{PROJECT_NAME}}
> Version 0.1 · Status: Draft · Owner: wf-project-plan (updated by wf-wi-finalize to match as-built)

Architecture rules (stack, layers, boundaries) are fixed in `sad.md`; this document is the
project-specific design within them.

## 1. Context diagram
```mermaid
flowchart LR
  user([User]) --> client[Client]
  client --> api[API]
  api --> db[(Database)]
```

## 2. Data model (ERD)
```mermaid
erDiagram
  ENTITY_A ||--o{ ENTITY_B : has
```
| Entity | Description | Owner module | Notes (soft delete, audit, tenancy) |
|---|---|---|---|

## 3. Key flows (sequence diagrams)
### F1 — {{flow}}
```mermaid
sequenceDiagram
  participant U as User
  participant C as Client
  participant A as API
  U->>C: action
  C->>A: request
  A-->>C: response
```

## 4. State machines
```mermaid
stateDiagram-v2
  [*] --> Draft
```

## 5. API overview
| Module | Resource | Base path | Notes |
|---|---|---|---|
Detailed contracts live in each WI PRD; the consolidated contract (OpenAPI or table) is kept at
{{API_SPEC_PATH}}.

## 6. Integration map
| System | Direction | Protocol | Auth | Failure handling |
|---|---|---|---|---|

## 7. Cross-cutting
Auth & session, authorization model, audit logging, i18n, file storage, background jobs, caching.
