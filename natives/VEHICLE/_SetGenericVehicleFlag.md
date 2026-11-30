---
ns: VEHICLE
aliases: ["_SET_GANG_VEHICLE"]
confidence: rage.tools estimate low
---
## _SET_GENERIC_VEHICLE_FLAG

```c
// 0xB45E11C68DBF9030
void _SET_GENERIC_VEHICLE_FLAG(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F9F0",
 "calls": 102,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_GENERIC_VEHICLE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle,bool): if the entity has component slot 0x12, its byte +0xA0 = bool; 98 call sites almost all pass 0 on mission vehicles during setup beside SET_VEHICLE_IS_CONSIDERED_BY_PLAYER and transport config flags; meaning of the flag unknown."
}
```
