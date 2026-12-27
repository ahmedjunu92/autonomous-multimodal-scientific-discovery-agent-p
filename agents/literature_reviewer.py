class LiteratureReviewer:
    def create_entries(self,papers):
        out=[]
        for i,p in enumerate(papers,1):
            authors=", ".join(p.get("authors",[])[:4]) or "Authors not listed"
            if len(p.get("authors",[]))>4:authors+=", et al."
            out.append({"number":i,"title":p.get("title","Untitled"),"authors":authors,"published":p.get("published","Not listed"),"source":p.get("source","Unknown"),"url":p.get("url",""),"abstract":p.get("abstract","") or "No abstract available."})
        return out
