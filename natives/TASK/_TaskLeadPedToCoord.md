---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_LEAD_PED_TO_COORD

```c
// 0xC16F576B054990AC
void _TASK_LEAD_PED_TO_COORD(Entity p0, Ped targetPed, Any p2, Any p3, Any p4, Any p5, Any* p6, Any p7, Any p8, Any p9, Any* p10, Any p11, Any p12, Any p13, Any* p14, Any p15, Any p16, Any p17, Entity settingsEntity, Any* settings);
```

## Parameters
* **p0**:
* **targetPed**:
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
* **settingsEntity**:
* **settings**:

## Research
```json
{
 "rva": "0x044C7350",
 "calls": 3,
 "arg_cells": 23,
 "return_cells": 0,
 "evidence": "23 cells: FUN_1444e2400 lead family shared with 0x593B and TASK_LEAD_AND_CONVERSE helpers; scripts build a destination coord struct and distance settings (2.0/0.5/1.9/3.0), also inside sequences | third blind reading agrees: _TASK_LEAD_PED"
}
```
