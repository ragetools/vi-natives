---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_STATE

```c
// 0x204CB3441F2E2F57
void _SET_ENTITY_INTERACTION_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C14190",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int): FUN_143c26b70 -> FUN_142ff2da0, component-0x22 family; scripts pass 1 or 2 next to 945A and _SET_ENTITY_INTERACTION_FLAGS (D2E2); sorts before 945A"
}
```
