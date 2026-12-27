from collections import Counter
from tools.text_utils import tokenize
STOP=set("the and for with that this from are was were have has into using based study results paper research".split())
class AnalysisAgent:
    def analyse(self,papers,top_n=12):
        words=[w for p in papers for w in tokenize(p.get("abstract","")) if w not in STOP]
        return [{"term":w,"count":n} for w,n in Counter(words).most_common(top_n)]
