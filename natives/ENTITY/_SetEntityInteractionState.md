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
 "estimate_evidence": "Dynamic entity: writes int +0x8b8 of component 0x22 (queued add when missing; 0 writes without creating). Scripts pass 1 or 2 right before 945A and the interaction flags setter (D2E2) on loot props."
}
```
