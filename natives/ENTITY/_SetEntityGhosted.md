---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_GHOSTED

```c
// 0x26DDBE5C164B6E62
void _SET_ENTITY_GHOSTED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C13AC0",
 "calls": 219,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_GHOSTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: bit 0x100000 of entity +0x34; bracket _SET_ENTITY_FULLY_LOOTED..SET_ENTITY_HAS_GRAVITY (only list name SET_ENTITY_GHOSTED_FOR_GHOST_PLAYERS, V network); used on props with SET_DISABLE_BREAKING and on peds; meaning not found"
}
```
