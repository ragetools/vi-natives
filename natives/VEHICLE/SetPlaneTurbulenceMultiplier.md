---
ns: VEHICLE
confidence: rage.tools estimate medium
---
## SET_PLANE_TURBULENCE_MULTIPLIER

```c
// 0x7BD652D27F35005D
void SET_PLANE_TURBULENCE_MULTIPLIER(Entity p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A90ED0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::SET_PLANE_TURBULENCE_MULTIPLIER",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (vehicle, float, bool) -> 144aa0550: only vehicle type byte +0xfa == 1 (plane), value clamped to 0..1, stored at control component 144ec2d10 +0x128 and, when the bool is set, also at component 145057780 +0x334; introboatchase calls (plane, 0.0, 1); the only list name in _SET_PICKUP_ROPE_LENGTH_FOR_VEHICLE..SET_RANDOM_BOATS with plane+float semantics (GTA V's 0..1 turbulence); GTA V"
}
```
