# MCP setup per AI tool

The workflow uses two MCP servers. Both are optional — every skill has a fallback
(Context7 → official docs on the web; Playwright MCP → Playwright CLI scripts).

| Server | Command |
|---|---|
| Context7 (library docs) | `npx -y @upstash/context7-mcp@latest` |
| Playwright (browser) | `npx -y @playwright/mcp@latest` |

On Windows, if a tool cannot start `npx` directly, use `"command": "cmd", "args": ["/c", "npx", "-y", "…"]`.
Check your tool's current documentation if a format below has changed.

## Claude Code
The plugin ships `.mcp.json` — nothing to do. Without the plugin, project `.mcp.json`:
```json
{ "mcpServers": {
  "context7":   { "command": "npx", "args": ["-y", "@upstash/context7-mcp@latest"] },
  "playwright": { "command": "npx", "args": ["-y", "@playwright/mcp@latest"] } } }
```

## Cursor — `.cursor/mcp.json`
Same `mcpServers` JSON as above.

## VS Code / GitHub Copilot — `.vscode/mcp.json`
```json
{ "servers": {
  "context7":   { "type": "stdio", "command": "npx", "args": ["-y", "@upstash/context7-mcp@latest"] },
  "playwright": { "type": "stdio", "command": "npx", "args": ["-y", "@playwright/mcp@latest"] } } }
```

## OpenAI Codex CLI — `~/.codex/config.toml`
```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp@latest"]

[mcp_servers.playwright]
command = "npx"
args = ["-y", "@playwright/mcp@latest"]
```

## Gemini CLI — `.gemini/settings.json`
Same `mcpServers` JSON as Claude Code.

## OpenCode — `opencode.json`
```json
{ "mcp": {
  "context7":   { "type": "local", "command": ["npx", "-y", "@upstash/context7-mcp@latest"] },
  "playwright": { "type": "local", "command": ["npx", "-y", "@playwright/mcp@latest"] } } }
```
