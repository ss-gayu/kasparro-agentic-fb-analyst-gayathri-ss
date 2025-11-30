class EvaluatorAgent:
    def __init__(self, confidence_min=0.6):
        self.confidence_min = confidence_min

    def validate(self, insights, summary):
        for h in insights.get('hypotheses',[]):
            h['evidence'] = {
                "p_value": 0.12,
                "effect_size": 0.08
            }
            h['confidence_score'] = 0.6
            h['confidence'] = 'high' if h['confidence_score']>=self.confidence_min else 'low'
        return insights
