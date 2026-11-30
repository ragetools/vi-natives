---
ns: TASK
confidence: rage.tools exe-behaviour+list-signature-differs
---
## TASK_LEAD_AND_CONVERSE

```c
// 0xCC398F7355E68EE2
void TASK_LEAD_AND_CONVERSE(Entity p0, Ped p1, Any* p2, Any p3, Any p4, Any p5, Any* p6, Any p7, Any p8, Any p9, Any* p10, Any p11, Any p12, Any p13, Any* p14, Any p15, Any p16, Any p17, BOOL p18, float p19, float p20, float p21, float p22, float p23);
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
* **p14**:
* **p15**:
* **p16**:
* **p17**:
* **p18**:
* **p19**:
* **p20**:
* **p21**:
* **p22**:
* **p23**:

## Research
```json
{
 "rva": "0x044C7070",
 "calls": 89,
 "arg_cells": 26,
 "return_cells": 0,
 "evidence": "(ped, ped, route struct, ...) 26 cells -> FUN_1444e2bf0, script task 0x74 (TASK_KNOCKED_OUT 0x71 < 0x74), calls FUN_144b78800, the task-0xde setter 0xEA9D shares with the converse family; only TASK_LEAD_AND_CONVERSE and TASK_LEAD_HORSE sort here and the target is a ped"
}
```
