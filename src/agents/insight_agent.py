class InsightAgent:
    def __init__(self):
        pass

    def generate_insights(self, summary):
        hypotheses = []
        for c in summary.get('low_ctr_campaigns',[]):
            campaign = c['campaign_name']
            ctr = c['ctr']
            hypotheses.append({
                "campaign": campaign,
                "title": f"Low CTR for {campaign}",
                "description": f"Average CTR={ctr:.4f}. Hypothesis: creative messaging not resonating or audience fatigue.",
                "evidence_required": ["A/B creative performance", "audience frequency", "trend of impressions/clicks"],
                "confidence": "medium"
            })
        return {"hypotheses": hypotheses}
