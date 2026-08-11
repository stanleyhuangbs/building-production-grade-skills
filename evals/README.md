# Evaluation

Run identical prompts without and with the skill. Mark mandatory criteria as pass only when the response contains observable evidence.

```bash
python3 -m unittest discover -s tests -v
python3 skills/building-production-grade-skills/scripts/validate_architecture.py skills/building-production-grade-skills
```

The acceptance prompt is the 90-minute enterprise AI course. Negative prompts verify that the skill does not trigger for ordinary code or installation-only requests.
