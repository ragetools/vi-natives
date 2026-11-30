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
 "estimate_evidence": "Dynamic entity, slot<4: writes int +0x8c+slot*4 of component 0x22, -1 resets; scripts pass (2,0) on a carriable and on an ally ped. Same family as 47D1/B814; exact noun unknown."
}
```
