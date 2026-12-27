from tools.text_utils import clean_text
class DataAgent:
    def process(self,papers):
        result=[]; seen_urls=set(); seen_titles=set()
        for p in papers:
            x=dict(p); x["title"]=clean_text(x.get("title")); x["abstract"]=clean_text(x.get("abstract")); x["url"]=clean_text(x.get("url")); x["authors"]=[clean_text(a) for a in x.get("authors",[]) if clean_text(a)]
            url=x["url"].lower(); title="".join(c for c in x["title"].lower() if c.isalnum())
            if not x["title"] or url in seen_urls or title in seen_titles:continue
            if url:seen_urls.add(url)
            seen_titles.add(title); result.append(x)
        return result
