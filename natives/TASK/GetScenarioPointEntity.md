---
ns: TASK
aliases: ["_GET_SCENARIO_POINT_ENTITY"]
confidence: rage.tools estimate medium
---
## GET_SCENARIO_POINT_ENTITY

```c
// 0x1682C3978B98E9A1
Entity GET_SCENARIO_POINT_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445F020",
 "calls": 18,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "TASK::GET_SCENARIO_POINT_ENTITY",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: RDR name; (point) -> entity: 145e524b0 finds the point in 14ab5d000 and turns its attached-entity reference (+0x1c type, +0x20 id) into a handle; sits between B455 and _GET_SCENARIO_POINT_PED_IS_USING, below GET_SCENARIO_POINTS_IN_AREA"
}
```
