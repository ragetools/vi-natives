---
ns: TASK
aliases: ["TASK_FLEE_FROM_PED"]
confidence: rage.tools exe-ghidra-medium
---
## _TASK_FLEE_FROM_PED

```c
// 0xEEA36FAE7FABEB0A
void _TASK_FLEE_FROM_PED(Entity p0, Entity fleeTarget, int fleeStyle, Any flags, float p4, int p5, Entity p6);
```

## Parameters
* **p0**:
* **fleeTarget**:
* **fleeStyle**:
* **flags**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x044C5080",
 "calls": 650,
 "arg_cells": 10,
 "return_cells": 0,
 "evidence": "FUN_1444e9250: flee task 0x37 from a target ped, shares the flee builders with TASK_FLEE_COORD/TASK_FLEE_PED_VIA; 650 calls (ped, ped, 13, 0, 3.0, 4000, vehicle) match RDR2 TASK_FLEE_FROM_PED's signature",
 "estimate": "TASK::TASK_FLEE_FROM_PED",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (ped, ped, style, flags, float, int, entity) = 10 cells -> FUN_1444e9250 flee task 0x37 from the target ped; RDR2 name, untaken, sorts between TASK_FLEE_COORD and 0x6387 < TASK_FLEE_PED_VIA, and its RDR2 signature (Ped, Ped, int, int, float, int, Ped) fills the 10 cells exactly; not raised: the coord family is parallel (E668 10 cells, 1DA5 12, COORD_VIA 8, COORD 6 against EEA3 10, "
}
```
