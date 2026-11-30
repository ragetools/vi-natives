---
ns: TASK
confidence: rage.tools exe-ghidra-medium
---
## _GET_SCENARIO_POINT_COORDS

```c
// 0xDE9F8FD657BAD22C
Vector3 _GET_SCENARIO_POINT_COORDS(Entity scenarioPoint, BOOL worldSpace);
```

## Parameters
* **scenarioPoint**:
* **worldSpace**:

## Return value

## Research
```json
{
 "rva": "0x04461E80",
 "calls": 220,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "Resolves a scenario point (resolver shared with DELETE_SCENARIO_POINT) and returns its position, transformed by its attached entity's matrix when the bool is set; 222 call sites compare it with GET_ENTITY_COORDS of a ped using that scenario",
 "estimate": "TASK::_GET_SCENARIO_POINT_COORDS",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among REMOVE_SCENARIO_BLOCKING_AREA < REMOVE_SCENARIO_BLOCKING_AREAS < REQUEST_MODEL < REQUEST_THREAD_EXIT < GET_SCENARIO_POINT_COORDS < DOES_SCENARIO_POINT_EXIST < SCRIPT_THREAD_ITERATOR_GET_NEXT_THREAD_ID < SCRIPT_THREAD_ITERATOR_RESET < SET_ALL_MAPDATA_CULLED; "
}
```
