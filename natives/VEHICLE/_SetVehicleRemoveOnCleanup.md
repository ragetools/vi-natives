---
ns: VEHICLE
aliases: ["_SET_VEHICLE_REMOVE_AGGRESSIVELY"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_REMOVE_ON_CLEANUP

```c
// 0x045FA25F3C663376
void _SET_VEHICLE_REMOVE_ON_CLEANUP(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A943B0",
 "calls": 105,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_REMOVE_ON_CLEANUP",
 "estimate_confidence": "low",
 "estimate_evidence": "Component 0x26 flags +0x14 bit 1 set/cleared atomically; scripts call (veh,1) right before SET_VEHICLE_AS_NO_LONGER_NEEDED or when releasing vehicles"
}
```
