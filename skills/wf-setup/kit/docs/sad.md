# Software Architecture Document — {{PROJECT_NAME}}
> Fixed document (from boilerplate). Change only via ADR (deviation recorded in doc-register § Project Overrides).

## 1. Stack & versions
| Layer | Technology | Version |
|---|---|---|
| Frontend | {{}} | {{}} |
| Backend | {{}} | {{}} |
| Database | {{}} | {{}} |
| Testing | unit {{}}, integration {{}}, e2e Playwright | |
| Runtime / infra | Docker, {{}} | |

## 2. Layers & boundaries
```mermaid
flowchart TB
  UI[Client: pages → components → state → api-client] --> API[Server: routes/controllers → services → repositories]
  API --> DB[(Database)]
```
Rules: controllers hold no business logic; services hold no HTTP/DB specifics; repositories are the
only DB access; client calls the server only through the api-client layer; modules talk through
public service interfaces, not each other's repositories.

## 3. API style
{{REST + JSON, versioning, error format, pagination, auth scheme}}

## 4. Cross-cutting
AuthN/AuthZ, validation, error handling, logging, configuration, i18n, caching, background jobs.

## 5. Folder structure
{{tree}}
