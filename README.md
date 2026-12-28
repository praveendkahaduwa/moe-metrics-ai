# MOE and PVT Metrics AI

An application that produces the monthly financial impact report for the
school-transport Route Optimisation programme, and answers questions about it.

Python calculates every figure. The AI model chooses which function to run and
explains the result. It never calculates a number itself.

## Status

Milestone 1: project setup, business rules in config, first tests.

## Set up (Windows PowerShell)

```powershell
py -V:3.13 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the tests

```powershell
python -m pytest
```

## Folders

| Folder | What it holds |
|---|---|
| `config/` | Business rules, such as km limits and bus sizes |
| `src/` | Python code |
| `tests/` | Tests that prove the rules are applied correctly |
| `docs/` | Architecture and decisions |
| `data/` | Source files. Never committed to Git |
