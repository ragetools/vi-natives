---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ENABLE_VEHICLE_DIRECT_CONTROL

```c
// 0x12200912444685B0
void _ENABLE_VEHICLE_DIRECT_CONTROL(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81380",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_ENABLE_VEHICLE_DIRECT_CONTROL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) void: sets bit 8 of +0x10 of component 145299740 with change callback index 8, the neighbour bit of 0xA27B (bit 7); the drone script sets both to 1 when the player takes the drone camera; bracket after 0x68DE before 0x5EAC; noun a guess"
}
```
