---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_IS_SCRIPT_CONTROLLED_VEHICLE

```c
// 0x9C072E35609D58C4
void _SET_IS_SCRIPT_CONTROLLED_VEHICLE(Entity p0, BOOL p1);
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
 "estimate_evidence": "confidence:low: (vehicle, bool) component 0x30011 flags +0x14 bit 9, change code 0x29; sorts SET_HELI_RESIST_TO_EXPLOSION..SET_MISSION_TRAIN_AS_NO_LONGER_NEEDED; no new evidence"
}
```
