---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_RAPPEL_DOWN_WALL

```c
// 0x8F32D78F7BC2CA1D
void _TASK_RAPPEL_DOWN_WALL(Entity p0, Entity p1, Vector3 p2, Any p3, Entity p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044C7E20",
 "calls": 1,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "9 cells (ped, vector, vector, ?, settings struct) -> FUN_1444dfb60, script task 0xa0, directly below TASK_RAPPEL_FROM_HELI's 0xa1 and above TASK_PUT_PED_DIRECTLY_INTO_MELEE's 0x9f; the script places the ped at a coord with SET_ENTITY_ROTATION first; GTA V TASK_RAPPEL_DOWN_WALL is 8 cells, so the signature differs by one",
 "estimate": "TASK::TASK_RAPPEL_DOWN_WALL",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, vec, vec, float, rope ref) = 9 cells, the GTA V signature with the rope as a 2-cell ref (the script passes PHYSICS._ROPE_CREATE's result, the handler reads cell 8); rope-attachment helper; script task 0xa0 next to TASK_RAPPEL_FROM_HELI's 0xa1"
}
```
