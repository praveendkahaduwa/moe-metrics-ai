# Architecture

## 1. The problem

Every month I run Jupyter notebooks by hand to clean the MOE and PVT trip data, calculate the M1, M3 and M5 savings, build the Excel audit packs and Monthly Summary, check and reconcile the numbers, write the month-on-month commentary, and answer ad-hoc questions from finance, audit and project management. This application will take a single request like "generate the November report" and do all of that itself: fetch and validate the source files from SharePoint, run tested calculations and checks, produce the workbooks and commentary with every number traced to its source, and answer follow-up questions on demand.

## 2. From source file to report

1. **Fetch and validate.** The app gets the October trip file from SharePoint and checks it: the file is there, it isn't empty, it has the expected columns, and the dates fall in October. If anything fails, it stops and reports the problem.
2. **Filter.** It keeps only completed school trips (Home to School / School to Home) and removes activity, test and one-off trips. Every removed row is counted.
3. **Parse.** It reads the route key and the run of the day from each trip name, and links each trip to its station or school and its bus BO number.
4. **Clean the km.** For each route and run over the month it calculates the IQR fences. Trips under 1 km, over 200 km or outside the fences are replaced with the route median. The raw values stay untouched for audit.
5. **Reconcile.** Raw rows minus removed rows must equal rows used, with a difference of 0, before it moves on.
6. **Store.** The clean trips are saved to the database with a run log: file name, size, SHA-256 and config version.
7. **Calculate.** Tested Python functions combine the clean trips with the other inputs:
   - the RO plan km;
   - school days from the calendar;
   - bus size, KM/L and CPK;
   - fuel price and cost per bus from Finance;
   - billed buses.

   From these they produce M1 (buses avoided), M3 (km saved and fuel cost) and M5 (maintenance) per route, station or school.

8. **Check.** Validation runs: route match to the RO plan, bus counts, KM/L within its allowed range, summary equal to the sum of the details, and a re-run giving identical figures.
9. **Build the report.** The figures go into the October audit pack (Excel with formulas) and the Monthly Summary. The AI writes the commentary from these numbers and cites their source.
10. **Approve.** I review the report and approve it before it is saved back to SharePoint as final.

## 3. What the AI does, and what it must not do

Python code in the processing and storage layers finds the number. The AI layer explains it.

**Finding the number.** The LLM reads the question and calls a tool: get_metric(metric="M3", month="2026-10", station="Station A"). That tool is a tested Python function. It reads the October M3 result for that station from the database, which the metric engine calculated earlier from the cleaned trips, the RO plan km, the KM/L and the fuel price. The LLM never works out the figure itself.

**Explaining it.** The LLM takes what the tool returns and writes a plain-language answer:

- the saving in AED;
- the km saved, litres and fuel price behind it;
- how many routes were counted;
- the source: the October audit pack, sheet M3 Route Detail.

## 4. Why the rules are in config

The 200 km limit is a business rule, not program logic. The rule can change while the code stays the same.

- **One place to change it.** If finance or audit agree a new limit, say 150 km, I edit one line in the config. I don't touch the code, but I re-run the tests and compare the figures before using the new limit.
- **Audit trail.** The config file is versioned in Git and recorded in each run log. Anyone can see which limit was used for October and when it changed.
- **Same rules everywhere.** Cleaning, the checks, the commentary and the methodology answers all read the same value. One step can't quietly use 200 while another uses something else.
- **Testable and reusable.** The function just takes max_km as an input. I can test it with different limits, and the same code works for MOE and PVT, or another programme, with a different config.
- **The AI can't change it.** My Python function reads the rule from config and the LLM only calls the function, so a prompt can't change how the numbers are calculated. This matches the golden rule: "Business rules live in config, not in prompts."
