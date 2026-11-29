---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_AUTHORIZED_VEHICLE_ACCESS_FLAGS

```c
// 0x54C380911DBA2857
void _SET_AUTHORIZED_VEHICLE_ACCESS_FLAGS(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E3E0",
 "calls": 201,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_AUTHORIZED_VEHICLE_ACCESS_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int) component 0x3000A byte +0x3C00 = flags 1/4/16; the per-entity list after it is filled by 0xCCCFF473; sorts SET_ANIMAL_MOOD..SET_BIKE_ON_STAND; no list name fits"
}
```
