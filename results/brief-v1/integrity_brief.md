# Integrity brief — srt-gate

## Status
srt-gate — fail (I1 fail unbound 1; I3 pass (2 resolved, 0 unresolved))

## Reproduce
```
python path/to/manuscript-integrity-gate/scripts/audit_manuscript.py --project srt-gate --propose-bindings
python path/to/manuscript-integrity-gate/scripts/audit_manuscript.py --project srt-gate
python path/to/manuscript-integrity-gate/scripts/audit_manuscript.py --project srt-gate --online
```

## Checks

| Check | Status | Notes |
|-------|--------|-------|
| I1 numbers | fail | unbound buckets {'other': 1} |
| I2 protocol | n/a | |
| I3 references | pass | existence via Zenodo/Crossref/OSF APIs for identifiers in this draft — not a four-API ScientistOne audit; not citation support |
| I4 method–artifact | limited | |
| I5 overclaim | warn | |

## Residual human gates
none from this scan

## Evidence
- `results/integrity_audit.json`
- `results/unbound_result_claims.md`
