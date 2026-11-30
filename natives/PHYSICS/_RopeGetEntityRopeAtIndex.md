---
ns: PHYSICS
aliases: ["_ROPE_GET_ENTITY_ROPE"]
confidence: rage.tools estimate low
---
## _ROPE_GET_ENTITY_ROPE_AT_INDEX

```c
// 0xF0458EDECC7DE566
Entity _ROPE_GET_ENTITY_ROPE_AT_INDEX(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04461740",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 2,
 "estimate": "PHYSICS::_ROPE_GET_ENTITY_ROPE_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "Entity rope manager (144480080(entity,0)), 142e7cd60(mgr,a,b) picks one live rope (+0x28 == -1) and its object handle is returned; script passes (entity, f_18, f_1C) and checks for a null handle"
}
```
