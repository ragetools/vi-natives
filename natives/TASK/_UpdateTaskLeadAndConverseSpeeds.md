---
ns: TASK
aliases: ["_UPDATE_TASK_MOVE_SPEEDS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _UPDATE_TASK_LEAD_AND_CONVERSE_SPEEDS

```c
// 0xA15B990021F374EB
void _UPDATE_TASK_LEAD_AND_CONVERSE_SPEEDS(Ped p0, float p1, float p2, float p3, float p4, float p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x044CBF10",
 "calls": 54,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "Same task 0xDE lookup as 0xC554, stores five floats (e.g. 50/5/-1/-1/3) via a TASK_LEAD_AND_CONVERSE helper; scripts call it on waypoint progress checks | third blind reading agrees: _UPDATE_TASK_LEAD_AND_CONVERSE"
}
```
