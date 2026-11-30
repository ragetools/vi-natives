---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_IS_SCRIPT_CONTROLLED_VEHICLE

```c
// 0x9C072E35609D58C4
void _SET_IS_SCRIPT_CONTROLLED_VEHICLE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A900D0",
 "calls": 101,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_IS_SCRIPT_CONTROLLED_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool) -> vehicle AI component 0x30011 (144e24670) flags +0x14 bit9, change notification 0x29; set 1 after TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING and paired with 0xA802; 102 call sites; noun guessed"
}
```
