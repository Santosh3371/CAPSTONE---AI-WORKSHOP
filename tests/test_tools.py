import unittest
from datetime import date, timedelta

from graph_core import parse_route
from tools import days_until, draft_study_plan


class StudyToolsTests(unittest.TestCase):
    def test_days_until_accepts_iso_date(self):
        tomorrow = (date.today() + timedelta(days=1)).isoformat()
        self.assertIn("1 day(s)", days_until.invoke({"deadline": tomorrow}))

    def test_days_until_reports_invalid_input(self):
        result = days_until.invoke({"deadline": "next Friday"})
        self.assertIn("YYYY-MM-DD", result)

    def test_study_plan_splits_time_and_rejects_empty_topics(self):
        result = draft_study_plan.invoke(
            {"topics": "RAG, tools", "total_hours": 4}
        )
        self.assertIn("2.0 hour(s)", result)
        self.assertIn("Please provide one or more topics", draft_study_plan.invoke(
            {"topics": " , ", "total_hours": 4}
        ))

    def test_study_plan_rejects_non_positive_hours(self):
        result = draft_study_plan.invoke({"topics": "graphs", "total_hours": 0})
        self.assertIn("greater than 0", result)

    def test_route_parser_accepts_only_known_labels_and_has_a_fallback(self):
        self.assertEqual(parse_route("Route: tools"), "tools")
        self.assertEqual(parse_route("decline"), "decline")
        self.assertEqual(parse_route("I think this might be tools"), "docs")


if __name__ == "__main__":
    unittest.main()
