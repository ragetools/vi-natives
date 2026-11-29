---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_WORLD_SCENARIO_ACTIVE_FOR_PED

```c
// 0x7CB0E71ADB135764
BOOL _IS_WORLD_SCENARIO_ACTIVE_FOR_PED(Entity p0);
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
 "estimate": "TASK::_IS_WORLD_SCENARIO_ACTIVE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f3810: ped task tree +0x650, task type 0xDE, returns (task+0xD0 id & 0x1FC0000) == 0x80000; not the waypoint task (the waypoint natives are in the 0x4A8xxxx run); scripts use it as an alternative to IS_PED_USING_ANY_SCENARIO; task 0xDE unidentified"
}
```
