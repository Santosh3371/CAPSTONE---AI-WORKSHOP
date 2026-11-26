from datetime import date
import math

from langchain_core.tools import tool


@tool
def days_until(deadline: str) -> str:
    """Calculate how many days remain until an ISO date (YYYY-MM-DD) for a study deadline."""
    try:
        target = date.fromisoformat(deadline.strip())
    except (AttributeError, TypeError, ValueError):
        return "Please enter the deadline in YYYY-MM-DD format, for example 2026-12-15."

    difference = (target - date.today()).days
    if difference < 0:
        return f"That date was {-difference} day(s) ago."
    if difference == 0:
        return "The deadline is today."
    return f"There are {difference} day(s) until the deadline."


@tool
def draft_study_plan(topics: str, total_hours: float) -> str:
    """Draft an even study schedule for comma-separated topics and a positive number of hours; it does not schedule or send anything."""
    if not isinstance(topics, str):
        return "Please provide one or more topics separated by commas."
    topic_list = [topic.strip() for topic in topics.split(",") if topic.strip()]
    if not topic_list:
        return "Please provide one or more topics separated by commas."
    if len(topic_list) > 8:
        return "Please limit the plan to 8 topics."
    if not isinstance(total_hours, (int, float)) or not math.isfinite(total_hours):
        return "Please provide a finite number of study hours."
    if total_hours <= 0 or total_hours > 40:
        return "Study hours must be greater than 0 and no more than 40."

    hours_per_topic = total_hours / len(topic_list)
    lines = [
        f"- {topic}: {hours_per_topic:.1f} hour(s)"
        for topic in topic_list
    ]
    return f"Draft plan for {total_hours:g} hour(s):\n" + "\n".join(lines)


TOOLS = [days_until, draft_study_plan]
