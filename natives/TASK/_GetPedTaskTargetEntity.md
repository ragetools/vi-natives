---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_PED_TASK_TARGET_ENTITY

```c
// 0xBE6D5ABED21E81D5
Entity _GET_PED_TASK_TARGET_ENTITY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BF380",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "TASK::_GET_PED_TASK_TARGET_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f56f0(out, ped, int): task type 0x10A in tree +0x650, entity handle at +0x128 resolved through the entity pool into out; scripts compare the result with specific vehicles (0xEB4F tag lookups) after 0x715B(player); task unidentified"
}
```
