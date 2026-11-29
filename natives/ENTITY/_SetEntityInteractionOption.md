---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_OPTION

```c
// 0x47D1C2D7C2382381
void _SET_ENTITY_INTERACTION_OPTION(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C14070",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_OPTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, index<4, int): FUN_143c26c70 -> FUN_142ff25e0(entity, index, value, 0), the component-0x22 setter family (142ff2xxx) of this run; sorts _MODE (F3E7) < it < _PROMPT (B814)"
}
```
