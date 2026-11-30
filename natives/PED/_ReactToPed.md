---
ns: PED
confidence: rage.tools estimate low
---
## _REACT_TO_PED

```c
// 0xCB94482DD1E29278
void _REACT_TO_PED(Entity p0, Entity p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044C1E60",
 "calls": 46,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PED::_REACT_TO_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f20f0(ped,ped,bool,bool): both CPed; FUN_1444f2180 builds an event/response id 0x17BEF with 1500/3000 ms windows; scripts call it right before TASK_FLEE_PED or TASK_LEAVE_ANY_VEHICLE against the same ped"
}
```
