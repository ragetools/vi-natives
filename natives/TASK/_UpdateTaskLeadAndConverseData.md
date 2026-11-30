---
ns: TASK
aliases: ["_UPDATE_TASK_MOVE_AND_ATTACK_TARGET"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _UPDATE_TASK_LEAD_AND_CONVERSE_DATA

```c
// 0xC554E190C71CC675
void _UPDATE_TASK_LEAD_AND_CONVERSE_DATA(Entity p0, Any p1, Any p2, Any p3, Any p4, int p5, Any p6, Any p7, Any p8, Any p9, Any p10, Any p11, Any p12, Any p13, Any p14, Any p15, Any p16, BOOL p17);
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

## Research
```json
{
 "rva": "0x044CBE70",
 "calls": 32,
 "arg_cells": 19,
 "return_cells": 0,
 "evidence": "Finds the ped's running task type 0xDE (lookups shared only with TASK_LEAD_AND_CONVERSE) and copies a 16-cell struct (type, entity at +0x44) and a bool into it; scripts call it right after 0xA15B on an escorting ped. | adjudicated (new)"
}
```
