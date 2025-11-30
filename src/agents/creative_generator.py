import random
class CreativeGenerator:
    def __init__(self):
        random.seed(42)

    def generate(self, summary, validated_insights):
        creatives = []
        for h in validated_insights.get('hypotheses',[]):
            campaign = h['campaign']
            # create 4 variants per campaign
            variants = []
            for i in range(4):
                variants.append({
                    "campaign": campaign,
                    "variant_id": f"{campaign.replace(' ','_')}_v{i+1}",
                    "headline": f"{campaign} — New angle {i+1}",
                    "body": f"Try our bestselling undergarment. Variant {i+1}. Limited stock.",
                    "cta": random.choice(["Shop Now","Learn More","Limited Offer"])
                })
            creatives.append({"campaign":campaign,"creatives":variants})
        return {"creatives":[item for item in creatives]}
