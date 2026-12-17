# Threat Model — {{SCOPE}}
> Date: {{DATE}} · Scope: {{system | WI-ID}} · Method: STRIDE per trust boundary

## 1. Assets
| Asset | Sensitivity | Owner |
|---|---|---|

## 2. Trust boundaries & entry points
```mermaid
flowchart LR
  anon([Anonymous]) -->|HTTPS| edge[Edge / proxy]
  edge --> api[API]
  api --> db[(DB)]
```
| Entry point | Actor (trust level) | Auth | Input |
|---|---|---|---|

## 3. Threats
| ID | Entry point | STRIDE | Threat | Likelihood | Impact | Mitigation | Status | Test |
|---|---|---|---|---|---|---|---|---|

## 4. Needs validation (facts outside the repo)
| Item | Missing fact | Safe way to check | Owner |
|---|---|---|---|
