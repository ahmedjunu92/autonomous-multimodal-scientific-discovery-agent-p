class QuestionAgent:
    def generate(self,topic,papers,keywords):
        q=[f"What methods are currently used in {topic}?",f"What limitations are reported in research about {topic}?",f"How do approaches to {topic} compare in accuracy, cost, and practical use?",f"What data or experiments could test an improvement in {topic}?"]
        if keywords:q.append("How do these frequently used concepts relate to the topic: "+", ".join(x["term"] for x in keywords[:3])+"?")
        if not papers:q.append(f"Which reliable research sources should be searched first for {topic}?")
        return q
