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
 "estimate_evidence": "confidence:low: FUN_1444f20f0(ped, ped, -, bool): both resolved as CPed, FUN_145224aa0 then FUN_1444f2180 builds an event/response with id 0x17BEF and 1500/3000 ms windows (FUN_1403f7e30); scripts call (storyPed, PLAYER_PED_ID(), 0, 0) after SET_BLOCKING_OF_NON_TEMPORARY_EVENTS; verb a guess"
}
```
