import argparse
from dotenv import load_dotenv
from orchestration.orchestrator import ResearchOrchestrator
from examples.demo_data import DEMO_PAPERS

def main():
    p=argparse.ArgumentParser(description="Scientific research discovery prototype")
    p.add_argument("--topic")
    p.add_argument("--max-results",type=int,default=5)
    p.add_argument("--pdf",action="append",default=[])
    p.add_argument("--demo",action="store_true")
    p.add_argument("--csv")
    p.add_argument("--no-ai",action="store_true")
    a=p.parse_args()
    load_dotenv()
    if not a.demo and not a.topic: p.error("Provide --topic or use --demo")
    if a.max_results<1: p.error("--max-results must be 1 or more")
    topic=a.topic or "machine learning in medical diagnosis"
    result=ResearchOrchestrator().run(topic,a.max_results,a.pdf,DEMO_PAPERS if a.demo else None,a.csv,not a.no_ai)
    print("Workflow finished. Papers:",len(result["papers"]))
    print("Report:",result["report_path"])
    print("Database:",result["database_path"])
    for e in result["errors"]: print("Warning:",e)
if __name__=="__main__": main()
