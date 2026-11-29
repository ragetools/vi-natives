---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_PERCENT_HEALTH

```c
// 0x1721E2C44D50D142
float _GET_VEHICLE_PERCENT_HEALTH(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A86EE0",
 "calls": 42,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_PERCENT_HEALTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle, bool -> 141da8d70 float; every caller buckets it as undriveable / <0.5 / <0.95 / else (mechanic contact)"
}
```
