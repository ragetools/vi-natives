---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _GET_VEHICLE_PERCENT_HEALTH

```c
// 0x1721E2C44D50D142
float _GET_VEHICLE_PERCENT_HEALTH(Vehicle p0, BOOL includeAll);
```

## Parameters
* **p0**:
* **includeAll**:

## Return value

## Research
```json
{
 "rva": "0x04A86EE0",
 "calls": 42,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Vehicle damage component: 1.0 if none, else ratio over part list +0x150 (health thresholds 50/601); every caller buckets it with IS_VEHICLE_DRIVEABLE as <0.5 / <0.95 / else.",
 "estimate": "VEHICLE::_GET_VEHICLE_PERCENT_HEALTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle, bool -> 141da8d70 float; every caller buckets it as undriveable / <0.5 / <0.95 / else (mechanic contact)"
}
```
