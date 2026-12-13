"""Run with: python3 -m unittest discover tests"""
import csv, re, sys, unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
sys.path[:0] = [str(SKILLS / "cut-my-spend/scripts"), str(SKILLS / "api-cost-guard/scripts")]
import api_cost, spend_check  # noqa: E402

NAMES = {p.parent.name for p in SKILLS.glob("*/SKILL.md")}
TODAY = date(2026, 12, 13)


def row(now, plan, free="", rule="", stop=""):
    return dict(item="x", now_per_month=now, planned_per_month=plan, free_route_tried=free, stop_rule=rule, stop_date=stop)


def problems(*rows):
    return spend_check.check(list(rows), TODAY)[0]


class SpendCheck(unittest.TestCase):
    def test_same_or_lower_passes(self):
        self.assertEqual(problems(row("30", "30"), row("20", "0")), [])

    def test_any_higher_total_fails_even_with_paperwork(self):
        self.assertTrue(problems(row("10", "10.01", "asked", "stop at 5", "2027-01-31")))

    def test_new_cost_funded_by_cut_passes_only_with_all_fields(self):
        cut = row("100", "0")
        self.assertEqual(problems(cut, row("0", "50", "asked", "stop at 50", "2027-01-31")), [])
        self.assertTrue(problems(cut, row("0", "50", "", "stop at 50", "2027-01-31")))
        self.assertTrue(problems(cut, row("0", "50", "asked", "", "2027-01-31")))
        self.assertTrue(problems(cut, row("0", "50", "asked", "stop at 50", "soon")))
        self.assertTrue(problems(cut, row("0", "50", "asked", "stop at 50", "2026-01-01")))

    def test_bad_numbers_fail(self):
        for bad in ("", "-5", "NaN", "Infinity", "$20", "1,000", "abc"):
            self.assertTrue(problems(row(bad, "0")), bad)
            self.assertTrue(problems(row("50", bad)), bad)

    def test_empty_sheet_fails(self):
        self.assertTrue(problems())

    def test_example_is_not_expired_relative_to_release(self):
        with open(SKILLS / "cut-my-spend/templates/example-sheet.csv", newline="") as f:
            self.assertEqual(spend_check.check(list(csv.DictReader(f)), TODAY)[0], [])


class ApiCost(unittest.TestCase):
    def test_sum(self):
        run, usable, month = api_cost.estimate(500, 2000, 2, 500, 10, 1_000_000, 0, 0.6)
        self.assertAlmostEqual(run, 0.009)
        self.assertAlmostEqual(usable, 0.015)
        self.assertAlmostEqual(month, 7.5)

    def test_cap(self):
        self.assertEqual(api_cost.main(["--runs", "10", "--flat", "1", "--cap", "10"]), 0)
        self.assertEqual(api_cost.main(["--runs", "11", "--flat", "1", "--cap", "10"]), 1)

    def test_zero_price_rejected(self):
        with self.assertRaises(SystemExit):
            api_cost.main(["--runs", "10", "--cap", "10"])


class Skills(unittest.TestCase):
    def test_every_skill(self):
        self.assertEqual(len(NAMES), 33)
        for name in NAMES:
            with self.subTest(name):
                folder = SKILLS / name
                text = (folder / "SKILL.md").read_text()
                head = re.match(r"---\nname: (\S+)\ndescription: >-\n((?:  .*\n)+)---\n", text)
                self.assertEqual(head[1], name)
                self.assertLess(len(" ".join(head[2].split())), 1024)
                # "$1" style text is replaced with arguments when a skill loads.
                self.assertIsNone(re.search(r"\$\d|\$ARGUMENTS", text))
                for path in re.findall(r"`((?:references|templates|scripts)/[^` ]+)`", text):
                    self.assertTrue((folder / path).exists(), path)
                for ref in re.findall(r"`([a-z]+(?:-[a-z]+)+)`", text):
                    self.assertIn(ref, NAMES)
                cited = set(re.findall(r"\b[AF]\d{1,3}\b", text))
                if cited:
                    cases = (folder / "references/cases.md").read_text()
                    self.assertFalse([c for c in cited if f"| {c} |" not in cases])

    def test_readme_and_router_list_every_skill(self):
        for doc in (ROOT / "README.md", SKILLS / "start-here/SKILL.md"):
            text = doc.read_text()
            self.assertEqual([n for n in NAMES if f"`{n}`" not in text and n != doc.parent.name], [])


if __name__ == "__main__":
    unittest.main()
