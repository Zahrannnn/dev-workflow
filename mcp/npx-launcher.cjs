#!/usr/bin/env node
// Cross-platform `npx` for the plugin's MCP servers (declared in .zcode-plugin/plugin.json).
// ZCode starts stdio servers without a shell, and on Windows plain `npx` cannot be spawned that way
// (npx needs cmd.exe). This runs the npx that ships with the Node runtime running this script and
// falls back to npx on PATH. stdio is inherited, so the MCP JSON-RPC stream passes through unchanged.
const { spawn } = require("node:child_process");
const fs = require("node:fs");
const path = require("node:path");

const args = process.argv.slice(2);
const npxCli = path.join(path.dirname(process.execPath), "node_modules", "npm", "bin", "npx-cli.js");

const child = fs.existsSync(npxCli)
  ? spawn(process.execPath, [npxCli, ...args], { stdio: "inherit", windowsHide: true })
  : spawn(process.platform === "win32" ? "npx.cmd" : "npx", args,
      { stdio: "inherit", windowsHide: true, shell: process.platform === "win32" });

child.on("error", (err) => {
  console.error(`dev-workflow: cannot start npx — ${err.message}`);
  process.exit(1);
});
child.on("exit", (code) => {
  process.exit(code === null ? 1 : code);
});
