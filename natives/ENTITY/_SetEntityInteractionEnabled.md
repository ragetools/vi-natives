---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_ENABLED

```c
// 0xBEA341AD3E2DBFFF
void _SET_ENTITY_INTERACTION_ENABLED(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C13EC0",
 "calls": 86,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, slot<4, BOOL): BOOL creates component 0x21 if needed (deferred FUN_143c26e80) and calls FUN_1407393d0(comp, slot, BOOL, 2); scripts enable slots 1 and 2 on carriables (TASK_CARRIABLE, _SET_ENTITY_CARRYING_FLAG); same family as 8414"
}
```
