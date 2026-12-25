# README and Real Demo GIF — Design

## Intent
Give visitors a concise English introduction to the command-line AI coding agent and a real, visual demonstration of its tool-calling workflow.

## Goals
- Add a root `README.md` describing the agent, its supported tools, setup, and a runnable example.
- Add `assets/demo.gif`, showing a real run that asks the agent to execute `3 + 7 * 2` with the calculator.
- Embed the GIF in the README.

## Non-goals
- Change the agent, calculator, or tests.
- Include or reveal the local OpenRouter credential.
- Present a simulated interaction as a real run.

## Constraints
- The project is a Python 3.13+ CLI using `uv`, `python-dotenv`, and the OpenAI client pointed at OpenRouter.
- The app loads `OPENROUTER_API_KEY` from `.env` and exposes file tools rooted in `calculator/`.
- The existing calculator returns `17` for `3 + 7 * 2`; the demo must not change its files.
- README copy is in English. The GIF is a recording derived from a real successful execution.

## Approaches
- **Real execution recording (selected):** run the app with the existing local `.env`, capture the successful interaction, and render it as a terminal-style GIF. This is authentic and proves the real tool call.
- **Controlled mock:** predictable and does not require the API, but is not a real run.
- **Static screenshot:** not animated and does not show the tool workflow.

## Design
The README will explain the project, capabilities, prerequisites, environment setup, and a quick-start command. It will embed `assets/demo.gif`. The demo prompt will be read-only: ask the agent to run the calculator for `3 + 7 * 2` and report the result. The API key must never be copied into captured text, command output, README content, or other committed files. No product source files will be modified.
