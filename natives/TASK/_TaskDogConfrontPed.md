---
ns: TASK
aliases: ["_TASK_DEFEND_AGAINST_PED"]
confidence: rage.tools exe-ghidra-consensus
---
## _TASK_DOG_CONFRONT_PED

```c
// 0x204C99396C7344D9
void _TASK_DOG_CONFRONT_PED(Entity p0, Ped target, BOOL p2, float p3, float p4, float p5);
```

## Parameters
* **p0**:
* **target**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x044C4AF0",
 "calls": 11,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "FUN_1444ea700: builds task 0x17a (target +0x110, three floats), given as script task 0x20; call sites run it on dogs after _PED_EMOTIONAL_PRESET_LOCO_MOTION(ctaskdogconfront) against the player | blind second reading: _TASK_DOG_CONFRONT"
}
```
