---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _FORCE_VEHICLE_ENGINE_OFF

```c
// 0x480A9699F266E31D
void _FORCE_VEHICLE_ENGINE_OFF(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A818A0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_FORCE_VEHICLE_ENGINE_OFF",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) void: gets or adds a component through 1457604b0(DAT_14ab56e30, veh), sets +0x3078 bit 3 and +0x1e5e = bool; a boat script calls it with 1 after SET_VEHICLE_ENGINE_ON and SET_BOAT_ANCHOR(0); the model's estimate, unverified"
}
```
