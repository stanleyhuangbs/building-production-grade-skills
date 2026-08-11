---
name: building-production-grade-skills
description: Use when creating or upgrading a domain-specific agent skill that produces multiple artifacts, integrates optional connectors, or requires repeatable quality evaluation.
---

# Building Production-Grade Skills

Create the skill as an explicit set of contracts before writing its prose.

## Workflow

1. Write the trigger truth table: positive cases, exclusions, ambiguous cases, and neighboring skills. Read [trigger contracts](references/trigger-contracts.md).
2. Identify the domain, then load only its required reference plus shared contracts. Read [domain routing](references/domain-routing.md).
3. Ask at most two questions that would materially change the output. Otherwise state defaults and continue.
4. For two or more outputs, define one canonical JSON source, shared content IDs, output manifest, and drift checks. Read [canonical artifacts](references/canonical-artifacts.md) and copy [the schema template](templates/artifact-schema.json).
5. If a Connector, MCP server, API, or external tool may be used, define behavior for connected, unavailable, denied, and partial states. Read [connector fallbacks](references/connector-fallbacks.md).
6. Add density, provenance, copyright, safety, and failure rules. Read [quality guardrails](references/quality-guardrails.md).
7. Build RED/GREEN evals with shared, domain, trigger, question-budget, and cross-artifact criteria. Read [evaluation rubrics](references/evaluation-rubrics.md).
8. Validate the package and generated artifacts with the bundled scripts.

## Required deliverables

- a concise `SKILL.md` that routes to focused references;
- a trigger/exclusion truth table;
- domain-reference routing rules;
- a canonical schema and artifact manifest for multi-output work;
- connector fallback rules when external capabilities are mentioned;
- shared and domain-specific rubrics;
- baseline and skill-assisted eval evidence;
- licensing and provenance notes.

Use [the skill blueprint](templates/skill-blueprint.md) as the design worksheet. See [the K12 case study](references/k12-case-study.md) for the architectural pattern that inspired this workflow.

## Validation

```bash
python3 scripts/validate_architecture.py /path/to/skill
python3 scripts/check_artifact_consistency.py /path/to/canonical.json /path/to/manifest.json
```

Fix errors before calling the skill production-ready. Do not treat exact prose, a directory listing, or a successful render alone as behavioral proof.
