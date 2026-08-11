# Canonical artifacts

When a workflow creates two or more outputs, write shared content once in canonical JSON. Outputs reference stable shared IDs instead of copying text independently.

The canonical source must contain metadata, shared content, output records, validation rules, and provenance. The manifest must list required files, referenced shared IDs, matching metadata, export formats, and hashes.

Renderers may transform layout but must not invent or silently rewrite shared facts. Validate titles, objectives, terminology, timing, version, and shared IDs across every artifact.
