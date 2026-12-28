# Decisions

## 001: Business rules live in YAML config

- Date: 2026-12-28
- Decision: limits and rates are read from `config/*.yaml`.
- Why: one place to change a rule, and Git records who changed it and when.
- Alternatives considered: typing them in the code; an Excel sheet.

## 002: The AI model never calculates a figure

- Date: 2026-12-28
- Decision: every number comes from a tested Python function.
- Why: figures must be repeatable and traceable for audit.
- Alternatives considered: letting the model calculate from the data.

# Open questions

| # | Question | Needed by |
|---|---|---|
| 1 | Is this code allowed in a personal GitHub repository? | Before the first push |
| 2 | Who approves Azure OpenAI and SharePoint access? | Milestones 9 and 13 |
| 3 | What is k in the IQR fences, and which quartile method is used? | Milestone 3 |
| 4 | Does CPK include fuel? If so, M3 and M5 may overlap. | Milestone 4 |
| 5 | Where are figures rounded: route, station or total? | Milestone 4 |
| 6 | Which result is official: Python or the Excel formulas? | Milestone 8 |
