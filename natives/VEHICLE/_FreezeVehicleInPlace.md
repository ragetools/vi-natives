---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _FREEZE_VEHICLE_IN_PLACE

```c
// 0xDC987046E61C3B9E
void _FREEZE_VEHICLE_IN_PLACE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81900",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_FREEZE_VEHICLE_IN_PLACE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) void: component 144f80af0 -> 1438090b0(component+0x7a0, bool); boat and plane scripts call it with 1 right after SET_BOAT_ANCHOR(1) or SET_VEHICLE_LIGHTS; the model's estimate, unverified"
}
```
