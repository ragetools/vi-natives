---
ns: PED
aliases: ["_UNLOCK_PLAYER_TARGET_PED"]
confidence: rage.tools estimate low
---
## _UNDO_PED_LOCAL_PLAYER_LINK

```c
// 0xC4988E95A49C8290
void _UNDO_PED_LOCAL_PLAYER_LINK(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD9A40",
 "calls": 42,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_UNDO_PED_LOCAL_PLAYER_LINK",
 "estimate_confidence": "low",
 "estimate_evidence": "(Ped): takes the local player ped's component +0x10c8 and removes the ped's id (+0x9c) from its hash set at +0x1790 (count +0x17a0) under lock 0x1499aaa48; 42 sites call it when releasing peds after a timer."
}
```
