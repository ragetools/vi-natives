---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_PART_GROUP_CONDITION

```c
// 0x3D6794180DCB4191
void _SET_VEHICLE_PART_GROUP_CONDITION(Entity p0, unsigned int p1, unsigned int p2, BOOL p3, Entity p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x02B79490",
 "calls": 95,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_PART_GROUP_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, group hash, state hash, bool, source, weapon) -> FUN_1437fd500(comp, group, state, ..) with no part lookup; groups 0xC647B0E0/0x978A90CC are ones 0x93C6 reads; state 0x4B023845 unresolved"
}
```
