---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_EQUIP_ITEM

```c
// 0xCEEFB77101293046
BOOL _TASK_EQUIP_ITEM(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C4D60",
 "calls": 203,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_TASK_EQUIP_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444e9860: FUN_1444d5d90 creates an object from the struct model hash (struct+8) at a location (FUN_1419cdaa0), FUN_1444d60b0 gives the ped script task 0x31 (scripts poll GET_SCRIPT_TASK_STATUS(ped, 49)) or hands it over via FUN_141980f20(..., 0x1B7); the creator is shared by six other unnamed TASK handlers (0xFC28, 0x4853, 0x7446, 0x36B0, 0xF047, 0x26DC); the only list name in"
}
```
