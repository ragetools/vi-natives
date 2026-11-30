---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_TYPE

```c
// 0xC04F27725C76C9D0
void _SET_ENTITY_INTERACTION_TYPE(Entity p0, int p1, Hash p2);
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
 "estimate_evidence": "Dynamic entity, slot<4: stores a hash at +0x188+slot*4 of component 0x22 (0 clears); called right after PLAYER::_REGISTER_ENTITY_INTERACTION and with _SET_ENTITY_CARRYING_FLAG, slots 0..2."
}
```
