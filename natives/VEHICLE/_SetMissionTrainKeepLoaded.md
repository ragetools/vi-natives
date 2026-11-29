---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_MISSION_TRAIN_KEEP_LOADED

```c
// 0x7A846B2858D4E40C
void _SET_MISSION_TRAIN_KEEP_LOADED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A90810",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_MISSION_TRAIN_KEEP_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> only vehicle type byte 12..14 (trains), comp 0x2 -> +0x3c lead carriage -> flag +0x10 bit5; every caller passes a train with 1 beside SET_ENTITY_LOAD_COLLISION_FLAG and the train speed setters; sorts after SET_MISSION_TRAIN_COORDS; which flag is unknown"
}
```
