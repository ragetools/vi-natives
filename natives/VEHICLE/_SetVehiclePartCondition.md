---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_PART_CONDITION

```c
// 0x51DC189B5D8AEC27
void _SET_VEHICLE_PART_CONDITION(Entity p0, int p1, unsigned int p2, BOOL p3, Entity p4, int p5);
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
 "rva": "0x02B79380",
 "calls": 20,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_PART_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, part hash, state hash, bool, source entity, weapon): part lookup FUN_1414498f0 then FUN_1437fd400(comp, part, state, bool, src, weapon); state hashes 0xCD63A430/0x9791A1AE/0x97E26B67 unresolved; part-level twin of 0x3D67"
}
```
