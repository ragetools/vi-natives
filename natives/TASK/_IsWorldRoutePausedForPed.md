---
ns: TASK
aliases: ["_IS_WORLD_SCENARIO_ACTIVE_FOR_PED"]
confidence: rage.tools estimate low
---
## _IS_WORLD_ROUTE_PAUSED_FOR_PED

```c
// 0x7CB0E71ADB135764
BOOL _IS_WORLD_ROUTE_PAUSED_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C1030",
 "calls": 120,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_WORLD_ROUTE_PAUSED_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f3810: ped task tree +0x650, task type 0xDE, true when its state field (+0xD0 bits 18..24) == 2; scripts: if true and player near, 0xB6B0(ped,0); else if far 0xB6B0(ped,1); paired with GET_PED_WAYPOINT_PROGRESS"
}
```
