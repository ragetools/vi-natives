---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_AUTHORIZED_VEHICLE_ACCESS_FLAGS

```c
// 0x54C380911DBA2857
void _SET_AUTHORIZED_VEHICLE_ACCESS_FLAGS(Vehicle p0, int p1);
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
 "estimate_evidence": "(vehicle, int) component 0x3000A byte +0x3C00 = flags (scripts pass 1, 4, 16 in a row); the per-entity list beside it is filled by 0xCCCFF473(vehicle, ped, 8); flag-override helpers shared with _ACTIVATE_VEHICLE_FLAG_OVERRIDE"
}
```
