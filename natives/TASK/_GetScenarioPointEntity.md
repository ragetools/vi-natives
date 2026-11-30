---
ns: TASK
aliases: ["GET_SCENARIO_POINT_ENTITY"]
confidence: rage.tools exe-ghidra
---
## _GET_SCENARIO_POINT_ENTITY

```c
// 0x1682C3978B98E9A1
Entity _GET_SCENARIO_POINT_ENTITY(Entity scenarioPoint);
```

## Parameters
* **scenarioPoint**:

## Return value

## Research
```json
{
 "rva": "0x0445F020",
 "calls": 18,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(point)->entity: finds the point (14074a300), resolves its attached-entity ref (+0x1c type, +0x20 id) and returns the handle; scripts call GET_ENTITY_UPRIGHT_VALUE/GET_ENTITY_COORDS on it and fall back to point coords",
 "estimate": "TASK::GET_SCENARIO_POINT_ENTITY",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: RDR name; (point) -> entity: 145e524b0 finds the point in 14ab5d000 and turns its attached-entity reference (+0x1c type, +0x20 id) into a handle; sits between B455 and _GET_SCENARIO_POINT_PED_IS_USING, below GET_SCENARIO_POINTS_IN_AREA"
}
```
