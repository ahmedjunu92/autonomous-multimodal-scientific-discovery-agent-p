import requests, xml.etree.ElementTree as ET
BASE="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def search_pubmed(topic,max_results=5,timeout=25):
    h={"User-Agent":"StudentResearchDiscoveryAgent/1.0"}
    r=requests.get(BASE+"esearch.fcgi",params={"db":"pubmed","term":topic,"retmax":max_results,"retmode":"json"},timeout=timeout,headers=h); r.raise_for_status()
    ids=r.json().get("esearchresult",{}).get("idlist",[])
    if not ids:return []
    r=requests.get(BASE+"efetch.fcgi",params={"db":"pubmed","id":",".join(ids),"rettype":"abstract","retmode":"xml"},timeout=timeout,headers=h); r.raise_for_status()
    root=ET.fromstring(r.text); out=[]
    for a in root.findall(".//PubmedArticle"):
        pmid=a.findtext(".//PMID",default=""); node=a.find(".//ArticleTitle")
        title=" ".join("".join(node.itertext()).split()) if node is not None else ""
        authors=[]
        for x in a.findall(".//Author"):
            name=" ".join(v for v in [x.findtext("ForeName",default=""),x.findtext("LastName",default="")] if v)
            name=name or x.findtext("CollectiveName",default="")
            if name:authors.append(name)
        abstract=" ".join("".join(x.itertext()).strip() for x in a.findall(".//Abstract/AbstractText"))
        out.append({"title":title,"authors":authors,"published":a.findtext(".//PubDate/Year") or a.findtext(".//PubDate/MedlineDate",default="")[:4],"abstract":abstract,"url":f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/","source":"PubMed"})
    return out
