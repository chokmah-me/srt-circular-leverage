# Integrity brief — srt-circular-leverage

## Status
srt-circular-leverage — limited (I1 limited; I3 offline)

## Reproduce
```
python path/to/manuscript-integrity-gate/scripts/audit_manuscript.py --project srt-circular-leverage --propose-bindings
python path/to/manuscript-integrity-gate/scripts/audit_manuscript.py --project srt-circular-leverage
python path/to/manuscript-integrity-gate/scripts/audit_manuscript.py --project srt-circular-leverage --online
```

## Checks

| Check | Status | Notes |
|-------|--------|-------|
| I1 numbers | limited | unbound buckets {} |
| I2 protocol | limited | |
| I3 references | offline | offline — not zero hallucinations |
| I4 method–artifact | limited | |
| I5 overclaim | warn | |

## Residual human gates
none from this scan

## Evidence
- `results/integrity_audit.json`
- `results/unbound_result_claims.md`
