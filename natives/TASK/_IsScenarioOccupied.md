---
ns: TASK
aliases: ["IS_SCENARIO_OCCUPIED"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_SCENARIO_OCCUPIED

```c
// 0x33332A5EA41F82F3
BOOL _IS_SCENARIO_OCCUPIED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04460230",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Resolves a scenario point, checks its attached object, then scans the ped pool for peds using the point (distance test when bool); scripts skip TASK_USE_SCENARIO_POINT when it is true; takes a point, not coords as in GTA V",
 "estimate": "TASK::IS_SCENARIO_OCCUPIED",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (point, bool) -> bool: 144482720 tests the point's attached object (type 4) and scans peds (pool 14abb6918) using the point; GTA V/RDR name, the only list name between _IS_SCENARIO_INFO_FLAG_SET and _IS_SCENARIO_POINT_ACTIVE; VI takes a point handle instead of coords+range, the bool is onlyUsersActuallyAtScenario"
}
```
