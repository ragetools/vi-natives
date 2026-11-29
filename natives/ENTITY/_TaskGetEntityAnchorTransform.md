---
ns: ENTITY
confidence: rage.tools estimate low
---
## _TASK_GET_ENTITY_ANCHOR_TRANSFORM

```c
// 0xC4D79D4D2E1E1788
BOOL _TASK_GET_ENTITY_ANCHOR_TRANSFORM(Entity p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04468A40",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ENTITY::_TASK_GET_ENTITY_ANCHOR_TRANSFORM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity 2 cells, index (0 = archetype default via 142dffcc0), out struct) -> bool; 142dffc60 finds an entity-attached object by hash, 1417ac6d0 writes vf78 position to out+8, vf70 +0x30 rotation 16 bytes to out+0x18, vf110 int to out+0x28; called on TAG props (0x3E87DBFD88373C07) and peds; the object kind is unknown, word chosen only to sort before TERMINATE_THREAD"
}
```
