# Building Production-Grade Skills

A companion to general skill creators for complex domain workflows that must remain consistent, connector-aware, and measurable.

## What is unique

- legal-style trigger truth tables with explicit exclusions;
- domain-first lazy reference routing;
- no more than two material clarification questions;
- one canonical JSON source for every multi-artifact package;
- shared IDs and drift checks across outputs;
- capability-state fallbacks for Connectors, MCP, APIs, and tools;
- density, safety, copyright, and provenance guardrails;
- shared plus domain rubrics with RED/GREEN regression evidence.

## Use

Ask your agent to create or upgrade a domain-specific skill that produces several artifacts, relies on optional external capabilities, or needs reproducible evaluation. The agent loads `building-production-grade-skills` and follows the bundled blueprint.

## Validate

```bash
python3 -m unittest discover -s tests -v
python3 skills/building-production-grade-skills/scripts/validate_architecture.py \
  skills/building-production-grade-skills
```

## Provenance

The architecture was informed by patterns observed in Anthropic's Apache-2.0 [`k12-teacher-skills`](https://github.com/anthropics/k12-teacher-skills). See `NOTICE` for attribution.
