Planner Agent Prompt (structured)
Think:
- Decompose the user's query into subtasks: data_load, summarize, hypothesis_generation, validation, creative_generation.

Analyze:
- For each subtask, list inputs and outputs (JSON schema).
- Prioritize low-CTR campaigns for creative generation.

Conclude:
- Output a JSON plan with ordered tasks and brief instructions for each task.
