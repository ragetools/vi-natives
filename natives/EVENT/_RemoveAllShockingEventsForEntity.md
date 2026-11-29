---
ns: EVENT
confidence: rage.tools estimate low
---
## _REMOVE_ALL_SHOCKING_EVENTS_FOR_ENTITY

```c
// 0xFB9CDD3093F62E7C
void _REMOVE_ALL_SHOCKING_EVENTS_FOR_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C10990",
 "calls": 51,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "EVENT::_REMOVE_ALL_SHOCKING_EVENTS_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> component at archetype slot byte +0x52 (1450bb780) -> 143be3b50 (not decompilable); the bracket REMOVE_ALL_RACE..REMOVE_ALL_SHOCKING_EVENTS_OF_TYPE fits; 51 calls in mission cleanups with SET_ENTITY_NO_COLLISION_ENTITY, TASK_CLEAR_LOOK_AT"
}
```
