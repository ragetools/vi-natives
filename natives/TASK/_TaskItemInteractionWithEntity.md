---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_ITEM_INTERACTION_WITH_ENTITY

```c
// 0x1787362C8E3DD9D5
void _TASK_ITEM_INTERACTION_WITH_ENTITY(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C6E00",
 "calls": 60,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_TASK_ITEM_INTERACTION_WITH_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &struct {entity f_0, hash f_4C, ...}) -> FUN_1444e3710: task built by FUN_14154fb00, script task 0x6c (TASK_INVESTIGATE 0x6b, TASK_JUMP 0x70); scripts run it within 2 m of a named object; RDR2 TASK_ITEM_INTERACTION_2/_3 are the only bracket names"
}
```
