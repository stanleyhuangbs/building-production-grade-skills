# Connector fallbacks

Define a capability matrix before calling external systems.

| State | Required behavior |
|---|---|
| Connected | Query the minimum necessary source and cite what was used. |
| Unavailable | Continue with user-provided material or a clearly labeled local-only mode. |
| Permission denied | Explain the missing permission without exposing credentials; provide the smallest next action. |
| Partial or stale data | Mark gaps, dates, and uncertainty; do not silently fill them with model guesses. |

Never make connector availability a hidden prerequisite. Avoid exposing tokens, account details, private paths, or raw configuration.
