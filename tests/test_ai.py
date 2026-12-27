import json, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace
import pymupdf
from agents.ai_agent import AIAgent
from orchestration.orchestrator import ResearchOrchestrator
from examples.demo_data import DEMO_PAPERS

class FakeModels:
    def __init__(self, fail=False): self.fail = fail
    def generate_content(self, model, contents, config=None):
        if self.fail: raise RuntimeError("quota exceeded")
        if config is None: return SimpleNamespace(text="A test chart.")
        return SimpleNamespace(text=json.dumps({
            "summary": [{"text": "Supported point", "sources": ["1"]}, {"text": "Invented point", "sources": ["99"]}],
            "hypotheses": [{"statement": "Idea", "test": "Experiment", "sources": ["DATA"]}]}))

def run(folder, fail=False, **kw):
    ai = AIAgent(client=SimpleNamespace(models=FakeModels(fail)))
    app = ResearchOrchestrator(Path(folder)/"out", Path(folder)/"p.json", ai=ai)
    result = app.run("x", demo_papers=DEMO_PAPERS, **kw)
    return result, Path(result["report_path"]).read_text(encoding="utf-8")

class AITests(unittest.TestCase):
    def test_full_multimodal_run(self):
        with tempfile.TemporaryDirectory() as d:
            pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 200, 200), False)
            pix.set_rect(pix.irect, (255, 255, 255))
            for x in range(200):
                for y in range(200): pix.set_pixel(x, y, (x * 7 % 256, y * 13 % 256, x * y % 256))
            doc = pymupdf.open(); doc.new_page().insert_image(pymupdf.Rect(50, 50, 250, 250), pixmap=pix)
            doc.save(Path(d)/"a.pdf"); doc.close()
            result, report = run(d, pdf_paths=[Path(d)/"a.pdf"], csv_path="examples/sample_data.csv")
            self.assertEqual(result["errors"], [])
            for text in ("Supported point", "Idea", "A test chart.", "Correlation"):
                self.assertIn(text, report)
            self.assertNotIn("Invented point", report)
    def test_api_failure_keeps_report(self):
        with tempfile.TemporaryDirectory() as d:
            result, report = run(d, fail=True)
            self.assertIn("quota exceeded", result["errors"][0])
            self.assertIn(DEMO_PAPERS[0]["title"], report)

if __name__ == "__main__": unittest.main()
