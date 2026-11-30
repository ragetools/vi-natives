---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium-official
---
## SET_PLANE_TURBULENCE_MULTIPLIER

```c
// 0x7BD652D27F35005D
void SET_PLANE_TURBULENCE_MULTIPLIER(Vehicle p0, float multiplier, BOOL applyToAi);
```

## Parameters
* **p0**:
* **multiplier**:
* **applyToAi**:

## Research
```json
{
 "rva": "0x04A90ED0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Planes only (type +0xfa == 1); value clamped 0..1 stored in control component +0x128 and, when the bool is set, also in a second component +0x334; introboatchase passes 0; official GTA V name sorts in the window, extra bool vs GTA V",
 "estimate": "VEHICLE::SET_PLANE_TURBULENCE_MULTIPLIER",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (vehicle, float, bool) -> 144aa0550: only vehicle type byte +0xfa == 1 (plane), value clamped to 0..1, stored at control component 144ec2d10 +0x128 and, when the bool is set, also at component 145057780 +0x334; introboatchase calls (plane, 0.0, 1); the only list name in _SET_PICKUP_ROPE_LENGTH_FOR_VEHICLE..SET_RANDOM_BOATS with plane+float semantics (GTA V's 0..1 turbulence); GTA V"
}
```
