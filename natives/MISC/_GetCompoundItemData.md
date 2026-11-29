---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_COMPOUND_ITEM_DATA

```c
// 0x204BCBA2DC0FB235
Entity _GET_COMPOUND_ITEM_DATA(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C090D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "MISC::_GET_COMPOUND_ITEM_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, key) -> array view (ptr, count): 143c31440 searches the 24-byte entries at record +0xd0/+0xd8 (142af84b0) for key and returns its sub-array (+8 ptr, +0x10 count); one shared caller copies it into a script array; sorts GET_COLLISION_NORMAL_OF_LAST_HIT_FOR_ENTITY.._GET_CURRENT_GAME_MODE_HASH"
}
```
