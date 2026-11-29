---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_ITEM_INTERACTION_OBJECT_READY

```c
// 0xE9ED1A8859FB5412
void _SET_ITEM_INTERACTION_OBJECT_READY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C3620",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_ITEM_INTERACTION_OBJECT_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> FUN_1444edfb0: object only (type 4), component 0x22 (FUN_140a0aa60) byte +0x2b0 = 1 (deferred when missing); scripts call it after 0x588B18CE and FREEZE_ENTITY_POSITION, before 0xE7F6(ent, 0); meaning a guess"
}
```
