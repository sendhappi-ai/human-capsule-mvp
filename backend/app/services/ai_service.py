from collections import Counter

MILESTONE_HINTS = {
    "first": "milestone-first-time",
    "won": "achievement",
    "graduated": "education",
    "school": "education",
    "birthday": "birthday",
    "passed away": "memorial",
}


def auto_tag_entry(text: str) -> str:
    lowered = (text or "").lower()
    tags = [tag for phrase, tag in MILESTONE_HINTS.items() if phrase in lowered]
    if not tags:
        tags = ["general-memory"]
    return ",".join(Counter(tags).keys())


def generate_future_narrative(subject_name: str, horizon_years: int, context: str) -> str:
    return (
        f"Speculative projection for {subject_name} in {horizon_years} years: "
        f"Based on existing timeline themes ({context[:120]}), they may deepen strengths in learning, "
        "relationships, and creative pursuits. This is an AI-assisted estimate, not a factual prediction."
    )
