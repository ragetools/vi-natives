---
ns: TASK
aliases: ["_SET_SCENARIO_POINT_EXCLUSIVE"]
confidence: rage.tools estimate low
---
## _SET_SCENARIO_POINT_AVAILABLE

```c
// 0x43E850F1523BAFEF
void _SET_SCENARIO_POINT_AVAILABLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04462890",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_SET_SCENARIO_POINT_AVAILABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Scenario point lookup (manager 0x14ab5d000) then bit 24 of +0x50 = toggle; scripts call it with 1 after _SET_SCENARIO_POINT_ACTIVE(point,1) and before _SET_SCENARIO_POINT_FLAG 13/25/27; noun guessed"
}
```
