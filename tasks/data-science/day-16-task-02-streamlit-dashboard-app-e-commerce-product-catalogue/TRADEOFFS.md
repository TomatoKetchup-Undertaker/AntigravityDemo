# Trade-offs and next steps

## Choices

- The implementation uses a small, deterministic local example so tests and benchmark results can be reproduced without a paid service or remote dataset.
- Inputs are checked at the boundary and core logic stays in importable functions for testing.
- The benchmark reports a machine-specific elapsed time; it is useful for comparing runs on this machine, not as a universal performance guarantee.

## Limits

- Synthetic data does not capture every distribution, malformed source, or production traffic pattern in **E-commerce Product Catalogue**.
- Large-scale runs need adequate RAM and disk space; the SQLite join generator uses batches, while statistical and model workloads still use local memory.
- The Streamlit example is a local dashboard and does not provision a public hosting service.

## Next improvements

- Add representative, privacy-reviewed domain data and compare results against known answers.
- Add configurable structured logging, alerting, and deployment automation if this becomes a maintained service.
- Profile on the target deployment hardware before selecting production resource limits.
