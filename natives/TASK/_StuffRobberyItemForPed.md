---
ns: TASK
aliases: ["_SUB_TASK_PED_WITH_ENTITY"]
confidence: rage.tools estimate low
---
## _STUFF_ROBBERY_ITEM_FOR_PED

```c
// 0xA7EBF496566D6210
void _STUFF_ROBBERY_ITEM_FOR_PED(Entity p0, int p1, Hash p2, int p3, int p4, Entity p5, Entity p6, Hash p7, float p8, BOOL p9);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:

## Research
```json
{
 "rva": "0x04465080",
 "calls": 27,
 "arg_cells": 13,
 "return_cells": 0,
 "estimate": "TASK::_STUFF_ROBBERY_ITEM_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "mode < 3, robbery item resolved from (site, type, index) via the robbery-item lookup _TRIGGER_ROBBERY_ITEM_EVENT_WITH_ENTITY uses, target ped resolved, task given as script task 0x69; cashiercooperates/compound scripts hand items to the player"
}
```
