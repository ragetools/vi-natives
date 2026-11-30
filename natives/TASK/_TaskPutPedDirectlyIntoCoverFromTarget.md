---
ns: TASK
aliases: ["_TASK_PUT_PED_DIRECTLY_INTO_COVER_FROM_COORDS"]
confidence: rage.tools exe-ghidra-medium
---
## _TASK_PUT_PED_DIRECTLY_INTO_COVER_FROM_TARGET

```c
// 0x460656842075A7AA
void _TASK_PUT_PED_DIRECTLY_INTO_COVER_FROM_TARGET(Entity p0, Entity p1, Ped p2, Vector3 p3, Vector3 p4, int p5, BOOL p6, Any p7, BOOL p8, BOOL p9, int p10, BOOL p11, BOOL p12, BOOL p13);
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
* **p10**:
* **p11**:
* **p12**:
* **p13**:

## Research
```json
{
 "rva": "0x044C7C10",
 "calls": 19,
 "arg_cells": 19,
 "return_cells": 0,
 "evidence": "FUN_1444e0460 takes exactly one of a target ped, a target vehicle or target coords as the cover threat, then the cover task TASK_PUT_PED_DIRECTLY_INTO_COVER builds (script task 0x9e); scripts pass a ped or a coord as target; sorts just before TASK_PUT_PED_DIRECTLY_INTO_COVER"
}
```
