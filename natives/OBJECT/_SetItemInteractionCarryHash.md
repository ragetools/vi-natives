---
ns: OBJECT
aliases: ["_SET_ITEM_INTERACTION_ENTITY_MODE"]
confidence: rage.tools estimate low
---
## _SET_ITEM_INTERACTION_CARRY_HASH

```c
// 0x5CDA93460596EBD1
void _SET_ITEM_INTERACTION_CARRY_HASH(Object p0, int p1);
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
 "estimate": "OBJECT::_SET_ITEM_INTERACTION_CARRY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444ee0f0: object component 0x21 int +0xa80 = value, deferred via FUN_140651480 when missing; keysbosscleanup calls it with a hash after TASK_CARRIABLE on the object"
}
```
