class PlannerAgent:
    def __init__(self):
        pass

    def create_plan(self, query):
        plan = {
            "query": query,
            "tasks": [
                {"name":"load_data","desc":"Load sample data and create summaries"},
                {"name":"generate_insights","desc":"Produce hypotheses explaining ROAS/CTR changes"},
                {"name":"validate","desc":"Quantitatively validate hypotheses"},
                {"name":"generate_creatives","desc":"Produce creative variants for low-CTR campaigns"},
            ]
        }
        return plan
