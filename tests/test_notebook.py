import json
import re
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from robot_pet_notebook.core import (  # noqa: E402
    DEMO_ENTRIES, NotebookError, analyze, chart_svg, demo, score_entry, validate_entry)
from robot_pet_notebook.server import PORT, Handler  # noqa: E402
from robot_pet_notebook.web import I18N, PAGE  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BASE = dict(DEMO_ENTRIES[0])


class TestScoring(unittest.TestCase):
    def test_clinic_seal_benefit_and_verdict(self):
        s = score_entry(validate_entry(BASE, 0))
        self.assertEqual(s["calmGain"], 3.0)
        # engagement 8*5=40 + calm 3/10*30=9 + sessions 3/7*20=8.6
        self.assertEqual(s["benefitScore"], 57.6)
        self.assertIn("strong-calm-gain", s["notes"])
        self.assertIn("therapy-supervised", s["notes"])

    def test_recording_bird_flags_and_reconsider(self):
        bird = [e for e in demo()["entries"] if e["id"] == "P5"][0]
        for flag in ("no-calm-gain", "replaces-real-contact", "believes-alive",
                     "records-data", "high-maintenance", "high-cost"):
            self.assertIn(flag, bird["flags"])
        self.assertEqual(bird["verdict"], "reconsider")
        self.assertLess(bird["calmGain"], 0)

    def test_allergy_note_and_real_contact_protects(self):
        cat = [e for e in demo()["entries"] if e["id"] == "P2"][0]
        self.assertIn("allergy-friendly", cat["notes"])
        self.assertNotIn("replaces-real-contact", cat["flags"])

    def test_demo_deterministic_sorted_summary(self):
        a, b = demo(), analyze(DEMO_ENTRIES)
        self.assertEqual(a, b)
        self.assertEqual(a["count"], 6)
        self.assertEqual(a["keep"] + a["adjust"] + a["reconsider"], 6)
        scores = [e["suitability"] for e in a["entries"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertEqual(a["best"], a["entries"][0]["name"])

    def test_validation_rejects_bad_fields(self):
        for bad in ({**BASE, "petType": "dragon"}, {**BASE, "setting": "moon"},
                    {**BASE, "engagement": 11}, {**BASE, "recordsData": "yes"}):
            with self.assertRaises(NotebookError):
                analyze([bad])
        with self.assertRaises(NotebookError):
            analyze({"entries": []})
        with self.assertRaises(NotebookError):
            analyze(42)

    def test_chart_deterministic_cyan(self):
        svg = chart_svg()
        self.assertEqual(svg, chart_svg())
        self.assertTrue(svg.startswith("<svg"))
        self.assertIn("#22d3ee", svg)
        self.assertIn("Harbor Seal at the Clinic", svg)


class TestI18n(unittest.TestCase):
    def test_dictionaries_same_keys_nonempty(self):
        en = set(I18N["en"])
        self.assertEqual(set(I18N["pt"]), en)
        self.assertEqual(set(I18N["es"]), en)
        for lang in ("en", "pt", "es"):
            for key, value in I18N[lang].items():
                self.assertTrue(value.strip(), f"{lang}.{key} empty")

    def test_page_embeds_i18n_selector_default_localstorage(self):
        m = re.search(r'<script id="i18n-data" type="application/json">(.*?)</script>',
                      PAGE, re.S)
        self.assertIsNotNone(m)
        data = json.loads(m.group(1))
        self.assertEqual(sorted(data), ["en", "es", "pt"])
        self.assertEqual(set(data["pt"]), set(data["en"]))
        self.assertEqual(set(data["es"]), set(data["en"]))
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGE)
        self.assertIn('localStorage.getItem("ara2090-lang") || "en"', PAGE)
        self.assertIn('localStorage.setItem("ara2090-lang"', PAGE)
        self.assertIn('<html lang="en">', PAGE)
        self.assertIn("#22d3ee", PAGE)
        self.assertIsNone(re.search(r"https?://(?!127\.0\.0\.1)", PAGE))

    def test_readmes_exist_and_link(self):
        files = ["README.md", "README.pt-BR.md", "README.es.md"]
        for name in files:
            text = (ROOT / name).read_text(encoding="utf-8")
            for other in files:
                if other != name:
                    self.assertIn(other, text[:1200], f"{name} must link {other}")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:20900", text)


class TestServer(unittest.TestCase):
    def test_endpoints(self):
        self.assertEqual(PORT, 20900)
        server = HTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{server.server_address[1]}"
        try:
            with urllib.request.urlopen(base + "/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara2090", "porta": 20900})
            with urllib.request.urlopen(base + "/api/demo") as r:
                self.assertEqual(json.load(r)["count"], 6)
            req = urllib.request.Request(
                base + "/api/notebook", method="POST",
                data=json.dumps({"entries": DEMO_ENTRIES[:2]}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["count"], 2)
            with urllib.request.urlopen(base + "/") as r:
                self.assertIn("ARA 2090", r.read().decode())
            bad = urllib.request.Request(base + "/api/notebook", method="POST",
                                         data=b"{nope")
            with self.assertRaises(urllib.error.HTTPError) as ctx:
                urllib.request.urlopen(bad)
            self.assertEqual(ctx.exception.code, 400)
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
