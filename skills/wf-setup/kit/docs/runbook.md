# Runbook — {{PROJECT_NAME}}
> Fixed document (from boilerplate). Change only via ADR. `wf-setup` copies the commands into `.wf/config.json`.

## Prerequisites
| Tool | Version |
|---|---|

## Commands
| Purpose | Command | Notes |
|---|---|---|
| Install | `{{CMD_INSTALL}}` | |
| Run (dev) | `{{CMD_RUN}}` | URL: {{DEV_URL}} |
| Lint | `{{CMD_LINT}}` | |
| Format | `{{CMD_FORMAT}}` | |
| Type-check | `{{CMD_TYPECHECK}}` | |
| Unit tests | `{{CMD_TEST_UNIT}}` | |
| Integration tests | `{{CMD_TEST_INTEGRATION}}` | needs DB: {{how}} |
| E2E tests | `{{CMD_TEST_E2E}}` | needs app running |
| Coverage | `{{CMD_COVERAGE}}` | |
| Build | `{{CMD_BUILD}}` | |
| Static analysis | `{{CMD_STATIC_ANALYSIS}}` | e.g. semgrep |
| Dependency audit | `{{CMD_DEPENDENCY_AUDIT}}` | |
| DB migrate / seed | `{{CMD_MIGRATE}}` / `{{CMD_SEED}}` | |

## Environments
| Env | URL | Deploy command | Config source |
|---|---|---|---|

## Deploy & rollback
## Backups & restore
## Monitoring & alerts
## Troubleshooting
