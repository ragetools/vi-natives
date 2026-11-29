---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_COMPONENT_HEALTH

```c
// 0x2E1C42EE7BB4BCA2
float _GET_COMPONENT_HEALTH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FEF60",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_COMPONENT_HEALTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity type 2/3/4, index) -> float: FUN_14450d4a0 validates the index on the fragment (FUN_1407d4330, FUN_145318280) then FUN_144e26e60(entity, index, 1); index comes from 0x3585EE0796705488(entity, \"safe_door\" 0x78A5C641) and is compared to 0.95/0.1/0, beside HAS_OBJECT_BEEN_BROKEN; sorts GET_CGOFFSET..GET_CURRENT_PLAYER_ID"
}
```
