---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_ANIM

```c
// 0x8414D42F14B206A7
void _SET_ENTITY_INTERACTION_ANIM(Entity p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C13E60",
 "calls": 11,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_ANIM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, slot<4, hash): hash != 0 -> FUN_142f7f190 stores it per slot on component 0x22 (FUN_1440cbc50), 0 -> FUN_141430060 clears +0x8c8+slot*4; script config field f_44 next to f_40 (B814) and f_78 (C04F); member of the 18-setter family on components 0x21/0x22 whose noun the first pass called INTERACTION; ANIM is a guess"
}
```
