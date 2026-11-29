---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_REQUIREMENT

```c
// 0xDCBB5EDFAD546A91
void _SET_ENTITY_INTERACTION_REQUIREMENT(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C14130",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_REQUIREMENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, index<4, int): FUN_143c26bc0 -> FUN_142ff27a0(entity, index, value), second index<4 setter of the same family; sorts after _PROMPT (B814) and before 204C"
}
```
