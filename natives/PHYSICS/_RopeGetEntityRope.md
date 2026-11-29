---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _ROPE_GET_ENTITY_ROPE

```c
// 0xF0458EDECC7DE566
Entity _ROPE_GET_ENTITY_ROPE(Entity p0, int p1, int p2);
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
 "estimate": "PHYSICS::_ROPE_GET_ENTITY_ROPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int, int) -> handle: 1444800e0 gets the entity's rope manager (144480080(entity, 0) via +0x9c) and 14447ffe0(.., a, b) returns a rope handle; script passes (entity, f_18 hash, f_1C index) and tests the result for default"
}
```
