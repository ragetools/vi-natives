---
ns: PED
confidence: rage.tools estimate low
---
## _UNBLOCK_PED_FLEE_TASK

```c
// 0xEDF5173E2EC6C616
void _UNBLOCK_PED_FLEE_TASK(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CB5D0",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_UNBLOCK_PED_FLEE_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped): under the decision-maker component lock (FUN_144fdf400 +0x300) FUN_1444d27a0 finds the ped's flee task (task 0x37 via FUN_141f7d210, or event-response 0x7d with sub-task 0xcf) and clears bit 31 of its flags qword +0x7b8; only call sites (stalledwatercraft) call it right before SET_PED_FLEE_ATTRIBUTES(2/8,0); meaning of bit 31 unproven; sorts before UNCUFF_PED"
}
```
