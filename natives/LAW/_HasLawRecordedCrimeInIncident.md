---
ns: LAW
confidence: rage.tools estimate low
---
## _HAS_LAW_RECORDED_CRIME_IN_INCIDENT

```c
// 0xA63AF79C781BB541
BOOL _HAS_LAW_RECORDED_CRIME_IN_INCIDENT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E88FC0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_HAS_LAW_RECORDED_CRIME_IN_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incidentId, hash) -> bool: FUN_141397390 incident then 142f42a50 scans +0x174 entries of 0x110 bytes at +0x180 for key +0x108 == hash; one caller guarded by IS_INCIDENT_VALID; the entries being crimes is a guess"
}
```
