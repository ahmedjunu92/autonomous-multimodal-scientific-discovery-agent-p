import requests, xml.etree.ElementTree as ET
URL="https://export.arxiv.org/api/query"
def search_arxiv(topic,max_results=5,timeout=25):
    query=" AND ".join(f"all:{w}" for w in topic.split()) or f"all:{topic}"
    r=requests.get(URL,params={"search_query":query,"start":0,"max_results":max_results,"sortBy":"relevance"},timeout=timeout,headers={"User-Agent":"StudentResearchDiscoveryAgent/1.0"})
    r.raise_for_status(); root=ET.fromstring(r.text); ns={"a":"http://www.w3.org/2005/Atom"}; out=[]
    for e in root.findall("a:entry",ns):
        out.append({"title":" ".join(e.findtext("a:title",default="",namespaces=ns).split()),"authors":[x.findtext("a:name",default="",namespaces=ns) for x in e.findall("a:author",ns)],"published":e.findtext("a:published",default="",namespaces=ns)[:10],"abstract":" ".join(e.findtext("a:summary",default="",namespaces=ns).split()),"url":e.findtext("a:id",default=""),"source":"arXiv"})
    return out
