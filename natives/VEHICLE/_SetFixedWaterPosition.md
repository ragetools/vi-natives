---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_FIXED_WATER_POSITION

```c
// 0xEE1A7C2D94AC0B47
void _SET_FIXED_WATER_POSITION(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F670",
 "calls": 30,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_FIXED_WATER_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> needs 144dd09f0 (+0x1580) or 14510e7b0; target 144dd0a10 +0xd0 or comp 0x30 +0x7a0, FUN_14193a2e0(x,bool,1); when enabling on vehicle type byte +0xFA 9..11 (boats per MAPS) first clears the comp 0x30 one; callers boat chases and stalledwatercraft beside FREEZE_ENTITY_POSITION; name a guess inside (SET_FISHING_BAIT..SET_FORCE_HD_VEHICLE)"
}
```
