---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_MOTION_STATE_ACTIVE

```c
// 0xB9F2DF547214DCD0
BOOL _IS_MOTION_STATE_ACTIVE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C0360",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_IS_MOTION_STATE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f4230(ped, hash): ped component FUN_1450ab0f0 list +0x50/+0x58 searched by hash (FUN_140504440), then FUN_140d34a30(entry, 0); scripts pass a stored hash field and return when false; sorts just below IS_MOVE_BLEND_RATIO_RUNNING (MOT < MOV); the motion word is the earlier estimate"
}
```
