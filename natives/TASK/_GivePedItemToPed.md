---
ns: TASK
aliases: ["_GREET_PED"]
confidence: rage.tools estimate low
---
## _GIVE_PED_ITEM_TO_PED

```c
// 0x4FC294013F87E677
void _GIVE_PED_ITEM_TO_PED(Ped p0, Ped p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044BF850",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "TASK::_GIVE_PED_ITEM_TO_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f4b60(ped, other, mode): mode 1 runs the FUN_1436c4310 check, builds a task FUN_1436c4c40(ped, other, mode) and gives it as script task 0x31; story calls it player->perschar with modes 1/2 before a 'handover' event"
}
```
