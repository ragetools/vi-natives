---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_FORCED

```c
// 0xBEA341AD3E2DBFFF
void _SET_ENTITY_INTERACTION_FORCED(Entity p0, int p1, BOOL p2);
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
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_FORCED",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, slot<4, BOOL): creates carriable component 0x21 if needed and calls FUN_1407393d0(comp, slot, BOOL, 2) (shared with TASK_CARRIABLE); scripts enable slots 0..2 on carriables before TASK_CARRIABLE."
}
```
