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
 "estimate_evidence": "Dynamic entity, slot<4: writes int +0x70+slot*4 of component 0x22 (queued add when missing, 0 clears), the interaction-setter family; scripts pass (0,1)/(2,1) on carriables beside TASK_CARRIABLE. Noun is a guess."
}
```
