import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from evolution_timeline.core import DEMO, MILESTONES, analyze, chart_svg
from evolution_timeline.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestEvolution(unittest.TestCase):
    def test_demo_nearest_kpg(self):
        s = analyze(DEMO)
        self.assertEqual(s["nearest_id"], "kpg")
        self.assertEqual(s["distance_mya"], 0)
        self.assertEqual(s["era_id"], "mesozoic")
    def test_older_younger_counts(self):
        s = analyze(DEMO)
        self.assertEqual((s["older"], s["younger"]), (7, 2))
    def test_today_focus(self):
        s = analyze({"focus_mya": 0})
        self.assertEqual(s["nearest_id"], "sapiens")
        self.assertEqual(s["younger"], 0)
    def test_deep_time_focus(self):
        s = analyze({"focus_mya": 4000})
        self.assertEqual(s["nearest_id"], "origin_life")
        self.assertEqual(s["older"], 0)
    def test_catalog_sorted_descending(self):
        ages = [m[1] for m in MILESTONES]
        self.assertEqual(ages, sorted(ages, reverse=True))
        self.assertEqual(len(MILESTONES), 10)
    def test_errors(self):
        for bad in [{"focus_mya": -1}, {"focus_mya": 5000}, {}, {"focus_mya": "66"}]:
            with self.assertRaises(ValueError):
                analyze(bad)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("origin_life", chart_svg())
    def test_trilingual_page(self):
        for needle in ['"en":', '"pt":', '"es":', "localStorage", "ara1622-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        for key in ["title", "subtitle", "hero", "kpg", "sapiens", "limits"]:
            self.assertEqual(len(re.findall(r'"' + key + r'":', PAGE)), 3, key)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif"]:
                self.assertIn(link, txt, f)
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/foco.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh))["nearest_id"], "kpg")

if __name__ == "__main__":
    unittest.main()
