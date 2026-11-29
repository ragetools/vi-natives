---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _SET_ENTITY_FACTION

```c
// 0xCA229D42023CE3E4
BOOL _SET_ENTITY_FACTION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C13940",
 "calls": 417,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "setter of shipped _GET_ENTITY_FACTION (5DC1, 3c09e00): the getter reads +0x14 of the component at ECS slot byte +0x41d (FUN_144fc04a0), this native writes +0x14 of the same component (FUN_140c7ff90, identical lookup; FUN_14154d1b0 notifies on change) or queues deferred task 0x35; bracket SET_ENTITY_DYNAMIC < SET_ENTITY_FACTION < _SET_ENTITY_FADE_IN"
}
```
