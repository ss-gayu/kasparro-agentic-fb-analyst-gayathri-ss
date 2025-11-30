# kasparro-agentic-fb-analyst-gayathri-ss

**Kasparro — Agentic Facebook Performance Analyst**  
This repository implements a multi-agent system that diagnoses Facebook Ads ROAS drops, validates hypotheses, and generates creative improvements for low-CTR campaigns.

## Quick start
```bash
python -V  # should be >= 3.10
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python src/run.py "Analyze ROAS drop in last 7 days"
```

## Data
Place the full CSV locally and set `DATA_CSV=/path/to/synthetic_fb_ads_undergarments.csv`  
A small sample is provided at `data/sample_fb_ads.csv`.

## Config
Edit `config/config.yaml` to change thresholds, random seed, and sample/full data switch.

## Outputs
- `reports/report.md`
- `reports/insights.json`
- `reports/creatives.json`

## Repo map
- `src/agents/` — planner.py, data_agent.py, insight_agent.py, evaluator.py, creative_generator.py
- `src/run.py` — CLI orchestrator
- `prompts/` — layered prompt templates
- `reports/` — example outputs
- `logs/` — JSON traces
- `data/` — sample dataset
