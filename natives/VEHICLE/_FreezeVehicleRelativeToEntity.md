---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _FREEZE_VEHICLE_RELATIVE_TO_ENTITY

```c
// 0x2CC5F65D18384C09
void _FREEZE_VEHICLE_RELATIVE_TO_ENTITY(Entity p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A819C0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_FREEZE_VEHICLE_RELATIVE_TO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, ped, bool) void: 142b8f1c0(ped, vehicle, bool); clubstealcar calls it with (tagged vehicle, PLAYER_PED_ID, 1); the model's estimate fits the bracket but the ped-vehicle operation is unread"
}
```
