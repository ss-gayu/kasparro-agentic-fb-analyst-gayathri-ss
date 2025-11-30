import argparse, json, os
from src.agents.planner import PlannerAgent
from src.agents.data_agent import DataAgent
from src.agents.insight_agent import InsightAgent
from src.agents.evaluator import EvaluatorAgent
from src.agents.creative_generator import CreativeGenerator
from pathlib import Path

def main(query):
    print(f"Running orchestration for query: {query}")

    # Initialize agents
    planner = PlannerAgent()
    plan = planner.create_plan(query)

    data_agent = DataAgent()
    summary = data_agent.load_and_summarize()

    insight_agent = InsightAgent()
    hypotheses = insight_agent.generate_insights(summary)

    evaluator = EvaluatorAgent()
    validated = evaluator.validate(hypotheses, summary)

    creative_gen = CreativeGenerator()
    creatives = creative_gen.generate(summary, validated)

    # Ensure reports folder exists
    Path("reports").mkdir(exist_ok=True)

    # Save insights
    with open("reports/insights.json", "w", encoding="utf-8") as f:
        json.dump(validated, f, indent=2)

    # Save creatives
    with open("reports/creatives.json", "w", encoding="utf-8") as f:
        json.dump(creatives, f, indent=2)

    # Build simple Markdown report
    report = [
        "# Agentic Report",
        f"Query: {query}",
        "## Top hypotheses and confidence:",
    ]

    # Add hypotheses
    for h in validated.get("hypotheses", []):
        report.append(f"- {h['title']} (confidence: {h['confidence']})")

    report.append("\n## Generated creatives:")

    # Add creatives (first variant of each campaign)
    for c in creatives.get("creatives", []):
        campaign = c["campaign"]
        first_variant = c["creatives"][0]  # use first variant
        headline = first_variant.get("headline", "No headline")
        report.append(f"- {campaign}: {headline[:80]}...")

    # Save Markdown report
    with open("reports/report.md", "w", encoding="utf-8") as f:
        f.write("\n".join(report))

    print("Reports written to reports/ (insights.json, creatives.json, report.md)")


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('query', type=str, help='Query string (e.g. Analyze ROAS drop)')
    args = parser.parse_args()
    main(args.query)
