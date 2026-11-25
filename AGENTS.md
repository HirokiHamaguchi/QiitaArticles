# Python execution

- Run Python and project tools from the repository root using
  `uv run --offline --no-sync --no-python-downloads <command>`.
- Use the existing environment. Leave downloads, installation, and environment
  creation or repair to the user, as required by the global instructions.
- If execution fails, check access restrictions before diagnosing a broken
  environment. Use the supported permission mechanism when needed; do not switch
  interpreters or recreate `.venv` as a workaround.
- Keep project-specific tests in their project directories, never in root `tests/`.
