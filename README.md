# Baltimore County Summer Camp Agent

This repository includes a lightweight AI-style discovery agent that crawls regional private-school summer-program pages and organizes discovered camps by **week start date**.

## What it does

- Checks a starter list of Baltimore-area private school summer pages.
- Extracts likely camp date ranges from page content.
- Filters results by date range, location terms, and program-type terms.
- Outputs organized schedules grouped by week (`.md` or `.json`).

## Run

```bash
python3 summer_camp_agent.py --year 2026 --output camp_schedule.md
```

JSON output:

```bash
python3 summer_camp_agent.py --year 2026 --output camp_schedule.json
```

## Filtering

Filter by date window:

```bash
python3 summer_camp_agent.py \
  --year 2026 \
  --start-date 2026-06-15 \
  --end-date 2026-07-31 \
  --output camp_schedule.md
```

Filter by locations and program types (repeat flags or use comma-separated values):

```bash
python3 summer_camp_agent.py \
  --year 2026 \
  --location "Towson,Baltimore" \
  --location "Lutherville" \
  --program-type "STEM,arts,sports" \
  --output camp_schedule.json
```

## Notes

- The current implementation uses standard-library crawling/parsing so it runs without extra dependencies.
- School pages and layouts change frequently; edit `DEFAULT_SCHOOLS` in `summer_camp_agent.py` to add/remove targets.
- Keyword filters match against school name, inferred title, evidence text snippet, and source URL.
