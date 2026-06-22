# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Create virtual environment
uv venv

# Install package in development mode
uv pip install -e .

# Start the MCP server
uv run main.py

# Run all tests
uv run pytest

# Run a single test
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_docx
```

## Architecture

This is a Python MCP (Model Context Protocol) server that exposes document-processing tools to AI assistants. The server is built with `FastMCP` from the `mcp` package.

- **`main.py`** — Server entry point. Instantiates `FastMCP`, registers tools, and calls `mcp.run()`.
- **`tools/`** — Each file contains one or more tool functions. Tools must be explicitly imported and registered in `main.py`.
- **`tests/`** — pytest suite with binary fixture files under `tests/fixtures/`.

The `binary_document_to_markdown` tool in `tools/document.py` is defined but **not yet registered** in `main.py`. Registering it requires adding `mcp.tool()(binary_document_to_markdown)` alongside the existing `add` registration.

## Code Style

Always apply appropriate type annotations to all function arguments and return values.

## Defining and Registering MCP Tools

**Define** tools as plain Python functions with full type annotations. Use `pydantic.Field` for parameter descriptions:

```python
from pydantic import Field

def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does"),
) -> ReturnType:
    """One-line summary.

    Detailed explanation of functionality.

    When to use (and not use) this tool.

    Examples:
        Input: ...
        Output: ...
    """
    # implementation
```

**Register** tools in `main.py` after instantiating the server:

```python
from tools.my_module import my_tool

mcp = FastMCP("docs")
mcp.tool()(my_tool)   # registers my_tool with the MCP server
mcp.run()
```

Tool docstrings are surfaced directly to AI assistants as the tool description, so they should explain functionality, when to use/avoid the tool, and include concrete input/output examples.
