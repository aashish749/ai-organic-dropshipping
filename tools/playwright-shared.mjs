#!/usr/bin/env node
// Shared Playwright browser for many chats at once (Claude Code + Codex + Hub chats).
//
// Problem it solves: a Chrome profile (~/.playwright-profile, holds all the logins) can only be
// opened by ONE Chrome. Before, every chat launched its own Chrome on it → "Browser is already in use".
//
// How: one shared Chrome runs on that profile with a local debug port. Every chat's Playwright MCP
// connects to it (--cdp-endpoint) and this proxy opens a NEW TAB for the chat before its first browser
// action, so chats never touch each other's pages. Same logins everywhere. When the chat ends,
// its tab is closed. browser_close only closes the chat's own tab, never the shared Chrome.
//
// Usage (MCP stdio server): node tools/playwright-shared.mjs
// Env: PW_SHARED_PORT (default 9290), PW_SHARED_PROFILE (default ~/.playwright-profile)

import { spawn, spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import readline from "node:readline";

const PORT = Number(process.env.PW_SHARED_PORT || 9290);
const PROFILE = process.env.PW_SHARED_PROFILE || path.join(os.homedir(), ".playwright-profile");
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const ENDPOINT = `http://127.0.0.1:${PORT}`;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const log = (m) => process.stderr.write(`[playwright-shared] ${m}\n`);

async function alive() {
  try {
    const r = await fetch(`${ENDPOINT}/json/version`, { signal: AbortSignal.timeout(1500) });
    return r.ok;
  } catch {
    return false;
  }
}

// Start the shared Chrome if it isn't running. Returns null on success, else an error text.
async function ensureChrome() {
  if (await alive()) return null;
  if (!fs.existsSync(CHROME)) return `Google Chrome not found at ${CHROME}.`;
  const lock = path.join(os.tmpdir(), "playwright-shared-chrome.lock");
  let got = false;
  for (let i = 0; i < 60 && !got; i++) {
    try {
      fs.mkdirSync(lock);
      got = true;
    } catch {
      try {
        if (Date.now() - fs.statSync(lock).mtimeMs > 60000) fs.rmSync(lock, { recursive: true, force: true });
      } catch {}
      if (await alive()) return null;
      await sleep(500);
    }
  }
  try {
    if (await alive()) return null;
    const holder = spawnSync("pgrep", ["-f", `Google Chrome.*--user-data-dir=${PROFILE}`]).stdout.toString().trim();
    if (holder) {
      return (
        `Another Chrome window (pid ${holder.split("\n").join(", ")}) has the shared profile ${PROFILE} open ` +
        `without the sharing port, so no chat can use it. Quit that Chrome window (Cmd+Q) and try again; ` +
        `the next browser action starts the shared Chrome by itself.`
      );
    }
    const c = spawn(
      CHROME,
      [`--user-data-dir=${PROFILE}`, `--remote-debugging-port=${PORT}`, "--no-first-run", "--no-default-browser-check"],
      { detached: true, stdio: "ignore" },
    );
    c.unref();
    for (let i = 0; i < 60; i++) {
      if (await alive()) return null;
      await sleep(500);
    }
    return `Started the shared Chrome but its port ${PORT} did not answer within 30s.`;
  } finally {
    if (got) fs.rmSync(lock, { recursive: true, force: true });
  }
}

// --- child: the real Playwright MCP, attached to the shared Chrome ---
const besideNode = path.join(path.dirname(process.execPath), "npx");
const NPX = fs.existsSync(besideNode) ? besideNode : "npx";
const child = spawn(NPX, ["-y", "@playwright/mcp@latest", "--cdp-endpoint", ENDPOINT], {
  stdio: ["pipe", "pipe", "inherit"],
});
child.on("exit", (code) => process.exit(code ?? 0));

const toClient = (obj) => process.stdout.write(JSON.stringify(obj) + "\n");
const toChild = (obj) => child.stdin.write(JSON.stringify(obj) + "\n");

const pending = new Map(); // our own request ids → resolver
let seq = 0;
function ownCall(name, args, timeoutMs = 30000) {
  const id = `__pw_shared_${++seq}`;
  return new Promise((resolve) => {
    const t = setTimeout(() => {
      pending.delete(id);
      resolve({ error: { message: "timeout" } });
    }, timeoutMs);
    pending.set(id, (msg) => {
      clearTimeout(t);
      resolve(msg);
    });
    toChild({ jsonrpc: "2.0", id, method: "tools/call", params: { name, arguments: args } });
  });
}

readline.createInterface({ input: child.stdout }).on("line", (line) => {
  if (!line.trim()) return;
  let msg;
  try {
    msg = JSON.parse(line);
  } catch {
    process.stdout.write(line + "\n");
    return;
  }
  if (msg.id !== undefined && pending.has(msg.id)) {
    const done = pending.get(msg.id);
    pending.delete(msg.id);
    done(msg);
    return;
  }
  toClient(msg);
});

// --- client → child, one message at a time so the tab is ready before the first action ---
let ownTab = false;
let chain = Promise.resolve();

async function handle(msg) {
  if (msg.method === "tools/call") {
    const name = msg.params?.name;
    if (!ownTab) {
      const err = await ensureChrome();
      if (err) {
        toClient({ jsonrpc: "2.0", id: msg.id, result: { content: [{ type: "text", text: `### Error\n${err}` }], isError: true } });
        return;
      }
      if (name === "browser_close") {
        toClient({ jsonrpc: "2.0", id: msg.id, result: { content: [{ type: "text", text: "No tab of this chat is open." }] } });
        return;
      }
      const r = await ownCall("browser_tabs", { action: "new" });
      if (r.error || r.result?.isError) {
        toClient({
          jsonrpc: "2.0",
          id: msg.id,
          result: { content: [{ type: "text", text: `### Error\nCould not open a tab for this chat in the shared browser: ${JSON.stringify(r.error || r.result).slice(0, 500)}` }], isError: true },
        });
        return;
      }
      ownTab = true;
    }
    if (name === "browser_close") {
      // Never close the shared Chrome: close only this chat's current tab.
      msg = { ...msg, params: { ...msg.params, name: "browser_tabs", arguments: { action: "close" } } };
      ownTab = false;
    }
  }
  toChild(msg);
}

readline.createInterface({ input: process.stdin }).on("line", (line) => {
  if (!line.trim()) return;
  let msg;
  try {
    msg = JSON.parse(line);
  } catch {
    child.stdin.write(line + "\n");
    return;
  }
  // Replies to the child's own requests (e.g. roots/list, which @playwright/mcp asks before its first
  // tool call) must skip the queue: queued behind the pending "open tab" call they deadlock it → timeout.
  if (msg.method === undefined) {
    toChild(msg);
    return;
  }
  chain = chain.then(() => handle(msg)).catch((e) => log(String(e)));
}).on("close", () => shutdown());

// Chat ended (stdin closed or killed): close this chat's tab, leave the shared Chrome running.
let shuttingDown = false;
async function shutdown() {
  if (shuttingDown) return;
  shuttingDown = true;
  setTimeout(() => process.exit(0), 6000).unref();
  await Promise.race([chain.catch(() => {}), sleep(2000)]);
  if (ownTab) await ownCall("browser_tabs", { action: "close" }, 4000);
  child.kill();
  process.exit(0);
}
for (const sig of ["SIGTERM", "SIGINT", "SIGHUP"]) process.on(sig, () => shutdown());
