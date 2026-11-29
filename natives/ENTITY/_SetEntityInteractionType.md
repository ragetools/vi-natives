---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_TYPE

```c
// 0xC04F27725C76C9D0
void _SET_ENTITY_INTERACTION_TYPE(Entity p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C142B0",
 "calls": 52,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, slot<4, hash): FUN_142ff2ac0 -> FUN_1440ca960 stores the hash at +0x188+slot*4 of component 0x22 (0 -> 142ff2bb0 clears); script config field f_78 with slot f_74; literal 0x292D2AB2"
}
```
