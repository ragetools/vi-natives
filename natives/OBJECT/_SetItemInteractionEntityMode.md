---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_ITEM_INTERACTION_ENTITY_MODE

```c
// 0x5CDA93460596EBD1
void _SET_ITEM_INTERACTION_ENTITY_MODE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C3560",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_ITEM_INTERACTION_ENTITY_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, int) -> FUN_1444ee0f0: component 0x21 (FUN_1450da490, the component 0x21B3 writes at +0x560), created deferred when missing; scripts call it after TASK_CARRIABLE on the object; noun a guess"
}
```
