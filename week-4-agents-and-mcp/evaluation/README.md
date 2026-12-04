# Evaluation evidence

Run:
```bash
python -m agri_agent.evaluation
```

The script writes `results.json` and agent trace events. It is not a substitute for human inspection: review all ten answers and correct any evaluation result whose success criterion was not met. Report the actual pass rate, average latency and average estimated cost in the root README. Set cost-per-million environment values from the provider's current pricing before reporting cost.
