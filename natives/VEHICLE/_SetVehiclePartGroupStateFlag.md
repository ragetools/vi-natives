---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_PART_GROUP_STATE_FLAG

```c
// 0xD525D75318B2353C
BOOL _SET_VEHICLE_PART_GROUP_STATE_FLAG(Entity p0, unsigned int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x02B791F0",
 "calls": 32,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "VEHICLE::_SET_VEHICLE_PART_GROUP_STATE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, group hash or 0, state hash) -> bool; callee 142b79f40 unreadable (Ghidra IO error); scripts call (veh,0,0x5B6B75E7) and (veh,0,0xA17451CA) next to SET_VEHICLE_WHEELS_CAN_BREAK and SET_VEHICLE_CAN_BE_VISIBLY_DAMAGED"
}
```
