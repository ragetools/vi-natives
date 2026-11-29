---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_THEFT_ALLOWED

```c
// 0x965BAB901B3D392E
void _SET_VEHICLE_THEFT_ALLOWED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A94AF0",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_THEFT_ALLOWED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> FUN_144a9c040: component FUN_144e4f2e0 byte +0x121 bit 6 (or pending FUN_1414c06b0 +0x20) and component FUN_144dc3fe0 byte +0x1c1 (or pending +1); scripts toggle it on mission vehicles with SET_VEHICLE_DOORS_LOCKED(7); bracket STRONG..TURRET_SPEED_THIS_FRAME; meaning not read"
}
```
