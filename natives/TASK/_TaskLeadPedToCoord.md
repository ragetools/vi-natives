---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_LEAD_PED_TO_COORD

```c
// 0xC16F576B054990AC
void _TASK_LEAD_PED_TO_COORD(Entity p0, Entity p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7, Any p8, Any p9, Any p10, Any p11, Any p12, Any p13, Any p14, Any p15, Any p16, Any p17, Entity p18, Any p19);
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

## Research
```json
{
 "rva": "0x044C7350",
 "calls": 3,
 "arg_cells": 23,
 "return_cells": 0,
 "estimate": "TASK::_TASK_LEAD_PED_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 23 cells (ped, ped, x, struct {f_0 mode, f_10 coord, f_34 nav flags 1027, f_40 2.0}, float struct) -> FUN_1444e2380 (halts in Ghidra); scripts build a destination coord struct and use it inside sequences; sibling of 0x593B; sorts before TASK_LEAVE_ANY_VEHICLE"
}
```
