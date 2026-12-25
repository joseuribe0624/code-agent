# README and Real Demo GIF Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add an English root README and an animated GIF demonstrating a real, read-only run of the CLI agent.

**Architecture:** Document the existing Python CLI and its actual setup. Capture a successful API-backed invocation that calls the calculator, then package the real output as a terminal-style GIF at `assets/demo.gif` and link it from the README.

**Tech Stack:** Markdown, existing Python 3.13+/`uv` project, local OpenRouter `.env`, installed `ffmpeg`.

**Spec:** `docs/superpowers/specs/2026-12-24-readme-demo-design.md`

## Global Constraints
- Do not read, print, copy, or commit the OpenRouter API key.
- Do not modify the calculator or agent source code.
- The demo must come from a successful real invocation, not a mock.
- Keep all README content in English and the GIF at `assets/demo.gif`.

## Review Focus
- A missing or invalid local API key must not cause credentials to enter output; abort safely instead of substituting a mock.
- API/model variability must not turn a failed run into a claimed success; only render a GIF after confirming the expected calculator output.
- The README's local GIF link must resolve from the repository root.
- The generated GIF must have multiple frames and be readable at normal README display size.
- No captured text or README content may contain credential material.

---

### Task 1: Create the English README

**Files:**
- Create: `README.md`

**Interfaces:**
- Consumes: project facts from `pyproject.toml`, `main.py`, `prompts.py`, and `call_function.py`.
- Produces: an overview, actual tool capabilities, prerequisites, `.env` setup guidance, a `uv` quick-start command, and an embedded link to `assets/demo.gif`.

- [x] **Step 1: Write `README.md` in English**

Describe this as a CLI coding agent that can list/read files, write files, and run Python files within the configured `calculator/` working directory. Document Python 3.13+, `uv`, `OPENROUTER_API_KEY`, and a quoted example prompt. Include `![Demo](assets/demo.gif)`. Do not include an actual credential.

- [x] **Step 2: Check README claims and asset link**

Verify setup instructions against `pyproject.toml` and `main.py`, and verify that the README points to the exact GIF path planned in Task 2.

### Task 2: Capture and package the real GIF

**Files:**
- Create: `assets/demo.gif`
- Temporary capture/rendering files: `/tmp/opencode/` only

**Interfaces:**
- Consumes: `README.md`'s documented demo scenario and existing `.env` loaded by `main.py`.
- Produces: an animated terminal-style GIF of a successful run executing `3 + 7 * 2` and reporting `17`.

- [x] **Step 1: Run the app with a read-only demo prompt**

Invoke `uv run main.py` with a prompt asking it to run `calculator/main.py` for `3 + 7 * 2` and explain the result. Capture output without echoing environment variables or the API key. Do not proceed if execution fails or output does not show `17`.

- [x] **Step 2: Render the captured successful interaction as `assets/demo.gif`**

Use the installed `ffmpeg` to make an animated terminal-style presentation from the real captured command/output. Keep temporary files outside the repository. Do not fabricate missing tool-call or result text.

- [x] **Step 3: Verify the artifact and README reference**

Check that `assets/demo.gif` is a valid multi-frame GIF, that its displayed text matches the captured successful run, that the README asset link resolves, and that no credentials appear in committed files. Confirm the calculator source remains unchanged.
