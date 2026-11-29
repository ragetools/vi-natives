---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_OFFSCREEN_RESPAWN_BEHIND_ENTITY

```c
// 0x9399B76927E69743
BOOL _SET_OFFSCREEN_RESPAWN_BEHIND_ENTITY(Entity p0, BOOL p1, Entity p2, Any p3, Any p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04A90730",
 "calls": 4,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "VEHICLE::_SET_OFFSCREEN_RESPAWN_BEHIND_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool, 3-cell data) -> bool: vehicle task 0x1df (1408a3b20 on the task tree) +0x5d8 = bool and a 28-byte block copied to +0x5dc..+0x5f4; freewaychallenge; the model's estimate only"
}
```
