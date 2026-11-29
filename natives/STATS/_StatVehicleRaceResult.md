---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_VEHICLE_RACE_RESULT

```c
// 0xE62D59A309DD7787
void _STAT_VEHICLE_RACE_RESULT(unsigned int p0, int p1, BOOL p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04464740",
 "calls": 4,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "STATS::_STAT_VEHICLE_RACE_RESULT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, hash, bool, x, x) -> 14447bfa0 (vehicle component 0x1E 144e68150, 144dd7540) posts a stats message; callers vehicleracing, streetracermeet (0x5D32A699, 0xC85C8052, 0, Method_4(vehicle), 0), motelmudclub"
}
```
