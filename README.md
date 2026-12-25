# AI Agent Project

A command-line AI coding agent built with Python and powered by OpenRouter. Give it a task in natural language and it can inspect files, read file contents, write files, and run Python programs in its configured working directory (`calculator/`).

## Demo

The GIF below shows the agent running the calculator for `3 + 7 * 2` and explaining the result.

![AI agent demo](assets/demo.gif)

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- An [OpenRouter API key](https://openrouter.ai/keys)

## Setup

Install the project dependencies:

```bash
uv sync
```

Create a `.env` file in the project root and add your key:

```dotenv
OPENROUTER_API_KEY=your_openrouter_api_key
```

Keep `.env` private; it is excluded from Git by `.gitignore`.

## Usage

Run the agent with a request:

```bash
uv run main.py "Run the calculator for 3 + 7 * 2 and explain the result."
```

Add `--verbose` to see tool calls and their results:

```bash
uv run main.py --verbose "Use the calculator to evaluate 3 + 7 * 2, then explain the result."
```

The available tools are `get_files_info`, `get_file_content`, `write_file`, and `run_python_file`. In this project, they operate within the `calculator/` working directory.
