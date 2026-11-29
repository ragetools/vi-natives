---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_POPULATION_TYPE_FOR_ENTITY

```c
// 0xB565357909C05D62
void _SET_POPULATION_TYPE_FOR_ENTITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91340",
 "calls": 1043,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_POPULATION_TYPE_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash): stores the hash at +0x20 of component 0x32 (FUN_14179bba0, created by FUN_14052a0c0(...,0x32,...)); its pair 0x769471CF0B53E802 (143eb8730) clears the same +0x20 and 0x3A650F2D87854D7D clears a string at +0x28 of it, both between CLEAR_OVERRIDE_WEATHER and CLEAR_ROOM_FOR_ENTITY, so the noun starts with P on both sides (consistent with this name); values come from fu"
}
```
