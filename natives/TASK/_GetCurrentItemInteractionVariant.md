---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_CURRENT_ITEM_INTERACTION_VARIANT

```c
// 0x3CC4FD795B03AF0A
int _GET_CURRENT_ITEM_INTERACTION_VARIANT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BE680",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_GET_CURRENT_ITEM_INTERACTION_VARIANT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6250(ped): ped item interaction FUN_144f3e9a0(+0x9C,0,-1) field +0x550, -1 when none; scripts compare it with 1/2 under IS_PED_RUNNING_TASK_ITEM_INTERACTION and set it back via 0x40E8B892FB88FC97(ped, value, bool); what the value means is unknown"
}
```
