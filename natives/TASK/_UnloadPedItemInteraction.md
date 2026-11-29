---
ns: TASK
confidence: rage.tools estimate low
---
## _UNLOAD_PED_ITEM_INTERACTION

```c
// 0x93245F0797E99747
void _UNLOAD_PED_ITEM_INTERACTION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CB6F0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_UNLOAD_PED_ITEM_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, id): component FUN_1404dd490(ped+0x9C), finds the id in its hash map (+0x50 buckets, +0x58 count; FUN_140504440) and FUN_142974740 unlinks and destroys the entry (FUN_141162530, count +0x60--); ids come from 0x5D521227FB0FD2B6 (first pass _LAUNCH_PED_ITEM_INTERACTION, same component); verb is a guess constrained by the UN prefix (< UNLOCK_)"
}
```
