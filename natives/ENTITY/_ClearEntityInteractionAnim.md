---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CLEAR_ENTITY_INTERACTION_ANIM

```c
// 0x71510E0E24F643D8
void _CLEAR_ENTITY_INTERACTION_ANIM(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C061C0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_ENTITY_INTERACTION_ANIM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, slot<4) -> FUN_141430060: zeroes +0x8c8+slot*4 of the +0x1e0 block of component 140a0aa60, exactly the 0-path of wave-3 _SET_ENTITY_INTERACTION_ANIM (8414); shared cleanup clears config field f_44 here, the field it set through 8414; noun inherited from the low setter"
}
```
