---
ns: VEHICLE
aliases: ["_SET_OFFSCREEN_RESPAWN_BEHIND_ENTITY"]
confidence: rage.tools estimate low
---
## _SET_NITROUS_AI_ENABLED

```c
// 0x9399B76927E69743
BOOL _SET_NITROUS_AI_ENABLED(Entity p0, BOOL p1, Entity p2, Any p3, Any p4);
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
 "estimate": "VEHICLE::_SET_NITROUS_AI_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool, 28-byte struct) -> bool: vehicle task 0x1df on the task tree +0x5d8 = bool, struct (times 5000/1000, 0.75) copied to +0x5dc..+0x5f4; freewaychallenge race vehicles; meaning guessed"
}
```
