---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_GENERIC_PART_RATIO

```c
// 0xA44FA5AF6C1D21B8
void _SET_GENERIC_PART_RATIO(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F990",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_GENERIC_PART_RATIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> only when the archetype +0x413 bit 0x20 is set: component 0x15 (14518cf60) parts; a value in [0,1] goes to the first part whose vfunc +0x40 is 0 (142504340), out of range resets them; called with 0 before SET_BOAT_ANCHOR; between _SET_GAME_OBJECT_FOR_PED and _SET_GLOBAL_WATER_HEIGHT_OFFSET; noun unknown"
}
```
