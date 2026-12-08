# Integrity brief — circular-networks-SRT-networks

## Status
circular-networks-SRT-networks — fail (I1 fail unbound 72; I3 pass (6 resolved, 0 unresolved))

## Reproduce
```
python path/to/manuscript-integrity-gate/scripts/audit_manuscript.py --project circular-networks-SRT-networks --propose-bindings
python path/to/manuscript-integrity-gate/scripts/audit_manuscript.py --project circular-networks-SRT-networks
python path/to/manuscript-integrity-gate/scripts/audit_manuscript.py --project circular-networks-SRT-networks --online
```

## Checks

| Check | Status | Notes |
|-------|--------|-------|
| I1 numbers | fail | unbound buckets {'other': 61, 'table_cell': 11} |
| I2 protocol | limited | |
| I3 references | pass | existence via Zenodo/Crossref/OSF APIs for identifiers in this draft — not a four-API ScientistOne audit; not citation support |
| I4 method–artifact | limited | |
| I5 overclaim | warn | |

## Residual human gates
Table I D_win means vs CSV: add mean_H1_D_win (and H3) from the 200-seed run, or change Table I to report D_all so it matches the file.

## Evidence
- `results/integrity_audit.json`
- `results/unbound_result_claims.md`
