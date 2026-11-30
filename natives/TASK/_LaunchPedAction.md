---
ns: TASK
aliases: ["_LAUNCH_PED_ITEM_INTERACTION"]
confidence: rage.tools estimate low
---
## _LAUNCH_PED_ACTION

```c
// 0x5D521227FB0FD2B6
int _LAUNCH_PED_ACTION(Ped p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044C10F0",
 "calls": 27,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "TASK::_LAUNCH_PED_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f3640: binary-searches a sorted definition table by hash, allocates a 0x680-byte object (FUN_1418fdb70) and adds it to a ped component, returning its id or -1; scripts store the id (heist/club scripts)"
}
```
