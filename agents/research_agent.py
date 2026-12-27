from data_ingestion.arxiv_loader import search_arxiv
from data_ingestion.pubmed_loader import search_pubmed
class ResearchAgent:
    def collect(self,topic,max_results=5):
        papers=[]; errors=[]
        for name,loader in [("arXiv",search_arxiv),("PubMed",search_pubmed)]:
            try:papers.extend(loader(topic,max_results))
            except Exception as e:errors.append(f"{name}: {type(e).__name__}: {e}")
        return papers,errors
