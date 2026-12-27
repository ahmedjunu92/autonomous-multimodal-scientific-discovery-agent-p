import tempfile,unittest
from pathlib import Path
from agents.data_agent import DataAgent
from agents.analysis_agent import AnalysisAgent
from orchestration.orchestrator import ResearchOrchestrator
class CoreTests(unittest.TestCase):
 def test_duplicates(self):self.assertEqual(len(DataAgent().process([{"title":"A","url":"u"},{"title":"B","url":"u"}])),1)
 def test_keywords(self):self.assertEqual(AnalysisAgent().analyse([{"abstract":"machine learning machine learning"}])[0],{"term":"machine","count":2})
 def test_complete_offline_run(self):
  demo=[{"title":"Sample Paper","authors":["A Author"],"published":"2024","abstract":"science data research methods","url":"https://example.org/a","source":"Demo"}]
  with tempfile.TemporaryDirectory() as d:
   app=ResearchOrchestrator(Path(d)/"out",Path(d)/"db"/"papers.json"); result=app.run("sample",demo_papers=demo,use_ai=False)
   self.assertEqual(len(result["papers"]),1); self.assertTrue(Path(result["report_path"]).exists()); self.assertIn("Sample Paper",Path(result["report_path"]).read_text(encoding="utf-8"))
 def test_same_title_different_url(self):self.assertEqual(len(DataAgent().process([{"title":"A Study.","url":"u1"},{"title":"a study","url":"u2"}])),1)
 def test_pdf_text_is_analysed(self):
  import pymupdf as fitz
  with tempfile.TemporaryDirectory() as d:
   pdf=Path(d)/"a.pdf"; doc=fitz.open(); doc.new_page().insert_text((72,72),"perovskite perovskite"); doc.save(pdf); doc.close()
   result=ResearchOrchestrator(Path(d)/"out",Path(d)/"papers.json").run("x",pdf_paths=[pdf],demo_papers=[],use_ai=False)
   self.assertEqual(result["errors"],[]); self.assertEqual(result["keywords"][0]["term"],"perovskite")
if __name__=="__main__":unittest.main()
