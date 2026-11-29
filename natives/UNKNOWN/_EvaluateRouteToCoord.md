---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _EVALUATE_ROUTE_TO_COORD

```c
// 0x257073C642C90323
BOOL _EVALUATE_ROUTE_TO_COORD(int p0, Vector3 p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0445D500",
 "calls": 16,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "UNKNOWN::_EVALUATE_ROUTE_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: twin of C8F7 (helper 1444870b0) writing mode +0xc30=1 instead of 0x101; scripts call it when a target exists and 0x921B8B8F86AFFA74 otherwise; sorts after C8F7 (EN<EV)"
}
```
