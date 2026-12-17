# Python CLI Diagnostics (`sysdiag-cli`)

A packaged Python command-line utility that inspects the Python runtime, free disk space, environment variables, and installed developer tools, outputting either a human-readable summary or structured JSON with exit codes.

## Installation
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Usage
```bash
# Human-readable report
sysdiag

# Structured JSON output
sysdiag --json

# Run unit tests
python -m unittest discover tests
```
