# Skill-assisted acceptance design

## Routing

Trigger: yes. The request creates five coordinated artifacts and requires repeatable validation. Domain: enterprise learning and development. Required references: shared artifact contract plus enterprise-training content rules. No clarification is necessary because audience, duration, format, editing, density, and publication scope are known.

## Canonical contract

`course.json` owns title, 90-minute timing, learning outcomes, shared definitions, business examples, exercises, 22 slide records, and speaker notes. `deck.html`, `speaker-notes.md`, `ai-task-card.html`, PNG files, and PDF are derived views. `manifest.json` records outputs, shared IDs, matching metadata, provenance, and hashes.

## Capability fallback

Rendering uses the local handwritten-PPT toolchain. If Chromium is unavailable, preserve the editable HTML, report export failure, and provide the exact rerun command. If permission is denied, do not change system configuration. Partial renders are not delivered as complete.

## Quality and evaluation

Every slide answers one question and contains definitions, decision rules, examples, or a reusable template. Safety-critical slides cover confidential data, permissions, hallucination, approval gates, and audit trails. Evaluation combines shared production criteria with enterprise-training criteria and checks metadata, timing, terminology, shared IDs, and required outputs across artifacts.
