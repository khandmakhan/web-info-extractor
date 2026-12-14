# AGENTS.md

## Project objectives

For OSSDT Assignment 3, build a Python CLI that prompts for a webpage URL
and prints the page title, unique link count and links in first-seen order.

- Fetch HTML with `requests`. Always set a timeout (10 seconds by default)
  and call `raise_for_status()` before parsing.
- Parse HTML with `beautifulsoup4`. Return an empty string for a missing title.
- Resolve relative anchor links against the final response URL after redirects.
  Keep valid HTTP and HTTPS links only. Skip empty, fragment-only and invalid
  references. Remove duplicates after resolving URLs.
- Return an empty list and a count of zero when no valid links exist.
- Report request failures and end-of-input on stderr with exit code 1.
  Return 0 on success.

## Project structure

```text
web-info-extractor/
  src/web_info_extractor/
    __init__.py             Exports main for the console entry point
    cli.py                  Prompts, output and exit codes
    extractor.py            WebInfoExtractor.fetch and .extract
    parser.py               parse_html, URL handling and PageInfo
  tests/
    test_cli.py             CLI output and errors
    test_extractor.py       Mocked requests, redirects and timeouts
    test_parser.py          HTML parsing and link handling
  .coverage                 Generated coverage data, currently tracked
  .gitignore                Git ignore rules
  .pre-commit-config.yaml   Local Ruff hooks
  .python-version           Python version selected by uv
  AGENTS.md                 Coding agent instructions
  README.md                 Project heading
  pyproject.toml            Dependencies, entry point, build and Ruff settings
  uv.lock                   Dependency versions resolved by uv
```

## Environment and usage

Run commands from the repository root with uv installed. The project requires
Python 3.10 or newer. Use Python 3.14 to match `.python-version`.

```sh
uv python install 3.14
uv sync --locked
```

The sync creates or updates `.venv` from `uv.lock` and includes the default
development group. Runtime dependencies are `requests` and `beautifulsoup4`.
Development dependencies are `pytest`, `pytest-cov`, `ruff` and `pre-commit`.

Start the program and enter a full HTTP or HTTPS URL at the prompt.

```sh
uv run web-info-extractor
```

## Tests and coverage

Run the suite, then measure statement and branch coverage.

```sh
uv run pytest
uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing
```

Require **100% statement coverage** and **at least 50% branch coverage**.
The combined Cover column alone cannot verify both targets. Check for zero
missed statements and review missing branch outcomes separately.

- Use local HTML and mocks or pytest's `monkeypatch` for HTTP requests and
  interactive input. Automated tests must never depend on real websites.
- Assert observable behavior, including returned values, request arguments,
  exceptions, output streams and exit codes. Cover meaningful branch outcomes.
- If coverage falls short, inspect missing lines and branches, add relevant
  tests and rerun. Never exclude business code, add `pragma: no cover` or
  change behavior solely to raise coverage.

## Ruff and pre-commit

Run lint and verify formatting without editing files.

```sh
uv run ruff check .
uv run ruff format --check .
```

To apply formatting across the project, run the following command and review
the diff for unrelated edits.

```sh
uv run ruff format .
```

Install the Git hook once per clone and verify the configured hooks across
all tracked files. Both local hooks check Python files for lint or formatting
issues. They do not run pytest.

```sh
uv run pre-commit install
uv run pre-commit run --all-files
```

## Coding agent and Git workflow

- Read this file and inspect relevant code and tests before editing. Follow
  the six assignment stages in order and implement only the requested scope.
- Follow PEP 8 and the configured Ruff rules. Use the 88-character formatting
  target, descriptive names and appropriate type hints.
- Keep HTTP fetching, HTML parsing and CLI handling separate. Keep core
  business code below 150 lines. Avoid unnecessary dependencies and complexity.
- Check `git status` before editing and review `git diff` afterward. Preserve
  user changes and avoid unrelated edits. Check for generated changes to
  `.coverage` after coverage runs.
- Run checks relevant to the change. Explain important decisions and report
  only verified results. Identify checks skipped or blocked.
- Allow user review before committing. Never commit without explicit approval.
  When authorized, stage only intended files and keep commits focused with
  meaningful messages. Preserve the history of each assignment stage.
  Do not amend, squash or rewrite existing commits without explicit approval.
