# Medical Diagnosis App

A local AI-powered medical diagnosis assistant that uses tools exposed via the Model Context Protocol (MCP) to search medical literature (e.g., PubMed) and help with differential diagnosis, symptom analysis, and treatment option exploration.

> This app is for informational and educational purposes only and is **not** a substitute for professional medical advice, diagnosis, or treatment.

## Features

- Symptom-based query input
- Tooling via MCP (e.g., PubMed search)
- Structured responses (possible conditions, risk factors, follow-up questions)
- Local development and execution using `uv`

## Requirements

- Python 3.10+ (recommended)
- [`uv`](https://github.com/astral-sh/uv) installed
- MCP-compatible model/runtime (e.g., OpenAI-compatible client or similar)
- Internet access for PubMed queries

## Installation

Clone the repository:

```bash
git clone "<your-repo-url>" "Medical Diagnosis App"
cd "Medical Diagnosis App"
```

Set up a virtual environment and install dependencies with `uv`:

```bash
uv venv
uv sync
```

If you are not using `uv`, you can instead run:

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## MCP Tools

This project exposes tools using the Model Context Protocol.

### Install MCP tool

`mcp_tool.py` defines the MCP tool(s) used by the model (e.g., PubMed search, medical guideline lookup).

To install or register the MCP tool with your MCP-compatible runtime:

```bash
mcp install mcp_tool.py
```

Depending on your MCP host, the command may differ; adapt `mcp install` to your specific environment (e.g., configuration file entry, CLI registration, etc.).

### Run MCP tool in dev mode

During development, run the tool in dev mode so that changes are picked up without a full reinstall:

```bash
uv run mcp dev mcp_tool.py
```

This typically:

- Starts the MCP server defined in `mcp_tool.py`
- Watches for code changes (depending on your setup)
- Exposes tools (e.g., `pubmed_search`) that the model can call

## Usage

1. Start the MCP tool server:

   ```bash
   uv run mcp dev mcp_tool.py
   ```

2. Start your MCP-compatible client / model runner and point it to the running MCP server.

3. Interact with the “Medical Diagnosis App” agent, providing:
   - Symptoms
   - Duration and severity
   - Existing conditions / medications
   - Relevant lab/imaging results

4. The app will:
   - Call MCP tools (e.g., PubMed) to fetch up-to-date literature
   - Summarize findings
   - Suggest possible conditions and follow-up questions

## Configuration

Typical configuration options (see the relevant config file, e.g. `config.py` or `.env`):

- API keys for medical content providers (if any)
- MCP server port / host
- Model name and parameters (temperature, max tokens, etc.)

Example `.env`:

```env
OPENAI_API_KEY=...
MCP_HOST=127.0.0.1
MCP_PORT=8080
MODEL_NAME=gpt-4.1
```

## Development

- Edit `mcp_tool.py` to add or modify tools (e.g., new endpoints for guidelines, drug interactions).
- Run tests (if present):

  ```bash
  uv run pytest
  ```

- Use `uv run mcp dev mcp_tool.py` during development to test new tools quickly.

## Limitations & Disclaimer

- Not intended for emergency use.
- May hallucinate or misinterpret medical information.
- Always verify information against trusted medical sources and consult a licensed clinician.

For urgent symptoms or emergencies, call your local emergency number immediately.
