#!/usr/bin/env python3
"""Summer camp discovery agent for Baltimore County private schools.

This script crawls provided school pages, extracts date ranges that look like
camp weeks, and groups discovered programs by week.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from dataclasses import dataclass, asdict
from typing import Iterable

# A practical starter set of private schools in and around Baltimore County.
DEFAULT_SCHOOLS: dict[str, list[str]] = {
    "Bryn Mawr School": [
        "https://www.brynmawrschool.org/summer-programs",
    ],
    "Gilman School": [
        "https://www.gilman.edu/summer",
    ],
    "McDonogh School": [
        "https://www.mcdonogh.org/summer-programs",
    ],
    "Friends School of Baltimore": [
        "https://www.friendsbalt.org/summer",
    ],
    "Roland Park Country School": [
        "https://www.rpcs.org/summer-programs",
    ],
    "Garrison Forest School": [
        "https://www.gfs.org/summer-programs",
    ],
    "St. Paul's School": [
        "https://www.stpaulsschool.org/summer-programs",
    ],
    "Notre Dame Preparatory School": [
        "https://www.ndp.org/summer-programs",
    ],
}

MONTH_MAP = {
    "jan": 1,
    "january": 1,
    "feb": 2,
    "february": 2,
    "mar": 3,
    "march": 3,
    "apr": 4,
    "april": 4,
    "may": 5,
    "jun": 6,
    "june": 6,
    "jul": 7,
    "july": 7,
    "aug": 8,
    "august": 8,
    "sep": 9,
    "sept": 9,
    "september": 9,
    "oct": 10,
    "october": 10,
    "nov": 11,
    "november": 11,
    "dec": 12,
    "december": 12,
}

DATE_RANGE_RE = re.compile(
    r"(?P<month1>Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|"
    r"Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:t|tember)?|Oct(?:ober)?|"
    r"Nov(?:ember)?|Dec(?:ember)?)\.?\s+"
    r"(?P<day1>\d{1,2})"
    r"(?:\s*(?:-|–|to)\s*"
    r"(?:(?P<month2>Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|"
    r"Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:t|tember)?|Oct(?:ober)?|"
    r"Nov(?:ember)?|Dec(?:ember)?)\.?\s+)?"
    r"(?P<day2>\d{1,2}))",
    re.IGNORECASE,
)

TITLE_RE = re.compile(r"\b(camp|summer|program|academy|clinic)\b", re.IGNORECASE)


@dataclass(slots=True)
class CampProgram:
    school: str
    title: str
    week_start: dt.date
    week_end: dt.date
    source_url: str
    evidence: str


class SummerCampAgent:
    def __init__(self, schools: dict[str, list[str]], year: int, timeout: int = 12) -> None:
        self.schools = schools
        self.year = year
        self.timeout = timeout

    def run(self) -> list[CampProgram]:
        programs: list[CampProgram] = []
        for school, urls in self.schools.items():
            for url in urls:
                content = self._download_text(url)
                if not content:
                    continue
                programs.extend(self._extract_programs(school, url, content))
        return self._deduplicate(programs)

    def _download_text(self, url: str) -> str:
        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (compatible; SummerCampAgent/1.0)",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                payload = response.read().decode("utf-8", errors="ignore")
                cleaned = html.unescape(payload)
                return re.sub(r"\s+", " ", cleaned)
        except (urllib.error.URLError, TimeoutError, ValueError):
            return ""

    def _extract_programs(self, school: str, url: str, text: str) -> list[CampProgram]:
        programs: list[CampProgram] = []
        for match in DATE_RANGE_RE.finditer(text):
            start, end = self._match_to_dates(match)
            if not start or not end:
                continue

            window_start = max(0, match.start() - 140)
            window_end = min(len(text), match.end() + 140)
            snippet = text[window_start:window_end].strip()

            if not TITLE_RE.search(snippet):
                # Skip ranges that likely are unrelated calendar content.
                continue

            title = self._infer_title(snippet)
            programs.append(
                CampProgram(
                    school=school,
                    title=title,
                    week_start=start,
                    week_end=end,
                    source_url=url,
                    evidence=snippet,
                )
            )
        return programs

    def _infer_title(self, snippet: str) -> str:
        cleaned = re.sub(r"<[^>]+>", " ", snippet)
        cleaned = re.sub(r"\s+", " ", cleaned).strip(" .:-")
        words = cleaned.split(" ")
        # Keep titles compact and readable.
        return " ".join(words[:14]) if words else "Summer Program"

    def _match_to_dates(self, match: re.Match[str]) -> tuple[dt.date | None, dt.date | None]:
        m1 = match.group("month1")
        d1 = int(match.group("day1"))
        m2 = match.group("month2") or m1
        d2 = int(match.group("day2"))

        month1 = MONTH_MAP.get(m1.lower().rstrip("."))
        month2 = MONTH_MAP.get(m2.lower().rstrip("."))
        if not month1 or not month2:
            return None, None

        try:
            start = dt.date(self.year, month1, d1)
            end = dt.date(self.year, month2, d2)
        except ValueError:
            return None, None

        if end < start:
            return None, None

        return start, end

    def _deduplicate(self, programs: Iterable[CampProgram]) -> list[CampProgram]:
        seen: set[tuple[str, str, dt.date, dt.date]] = set()
        unique: list[CampProgram] = []
        for item in programs:
            key = (item.school, item.title.lower(), item.week_start, item.week_end)
            if key in seen:
                continue
            seen.add(key)
            unique.append(item)
        return sorted(unique, key=lambda x: (x.week_start, x.school, x.title))


def group_by_week(programs: Iterable[CampProgram]) -> dict[str, list[CampProgram]]:
    grouped: dict[str, list[CampProgram]] = defaultdict(list)
    for program in programs:
        grouped[program.week_start.isoformat()].append(program)
    return dict(sorted(grouped.items(), key=lambda kv: kv[0]))


def parse_iso_date(value: str) -> dt.date:
    try:
        return dt.date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"Invalid date '{value}'. Use YYYY-MM-DD format."
        ) from exc


def parse_filters(raw_filters: list[str]) -> list[str]:
    terms: list[str] = []
    for raw in raw_filters:
        parts = [part.strip().lower() for part in raw.split(",")]
        terms.extend([part for part in parts if part])
    return terms


def program_matches_terms(program: CampProgram, terms: list[str]) -> bool:
    if not terms:
        return True
    search_space = " ".join(
        [program.school, program.title, program.evidence, program.source_url]
    ).lower()
    return any(term in search_space for term in terms)


def filter_programs(
    programs: Iterable[CampProgram],
    start_date: dt.date | None,
    end_date: dt.date | None,
    location_terms: list[str],
    program_type_terms: list[str],
) -> list[CampProgram]:
    filtered: list[CampProgram] = []
    for program in programs:
        if start_date and program.week_end < start_date:
            continue
        if end_date and program.week_start > end_date:
            continue
        if not program_matches_terms(program, location_terms):
            continue
        if not program_matches_terms(program, program_type_terms):
            continue
        filtered.append(program)
    return filtered


def to_markdown(grouped: dict[str, list[CampProgram]]) -> str:
    lines = ["# Baltimore County Private School Summer Camps", ""]
    if not grouped:
        lines.append("No camp programs were discovered. Try expanding the school URL list.")
        return "\n".join(lines)

    for week_start, camps in grouped.items():
        lines.append(f"## Week of {week_start}")
        for camp in camps:
            lines.append(
                f"- **{camp.school}** — {camp.title} "
                f"({camp.week_start.isoformat()} to {camp.week_end.isoformat()}) "
                f"[source]({camp.source_url})"
            )
        lines.append("")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--year", type=int, default=dt.date.today().year)
    parser.add_argument("--timeout", type=int, default=12)
    parser.add_argument(
        "--start-date",
        type=parse_iso_date,
        help="Filter: include camps ending on/after this date (YYYY-MM-DD).",
    )
    parser.add_argument(
        "--end-date",
        type=parse_iso_date,
        help="Filter: include camps starting on/before this date (YYYY-MM-DD).",
    )
    parser.add_argument(
        "--location",
        action="append",
        default=[],
        help="Filter by location keywords (repeat flag or use comma-separated values).",
    )
    parser.add_argument(
        "--program-type",
        action="append",
        default=[],
        help="Filter by program-type keywords (repeat flag or use comma-separated values).",
    )
    parser.add_argument(
        "--output",
        default="camp_schedule.md",
        help="Output path. Extension controls format (.md or .json).",
    )
    args = parser.parse_args()
    if args.start_date and args.end_date and args.start_date > args.end_date:
        parser.error("--start-date cannot be after --end-date")
    return args


def main() -> None:
    args = parse_args()
    agent = SummerCampAgent(DEFAULT_SCHOOLS, year=args.year, timeout=args.timeout)
    location_terms = parse_filters(args.location)
    program_type_terms = parse_filters(args.program_type)

    programs = filter_programs(
        agent.run(),
        start_date=args.start_date,
        end_date=args.end_date,
        location_terms=location_terms,
        program_type_terms=program_type_terms,
    )
    grouped = group_by_week(programs)

    if args.output.endswith(".json"):
        payload = {
            week: [asdict(camp) for camp in camps]
            for week, camps in grouped.items()
        }
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, default=str)
    else:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(to_markdown(grouped))

    print(f"Wrote {args.output} with {len(programs)} discovered programs.")


if __name__ == "__main__":
    main()
