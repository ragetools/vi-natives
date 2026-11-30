---
ns: ENTITY
aliases: ["_SET_ENTITY_ON_MOVING_PLATFORM"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_ONLY_DAMAGED_BY_ALLIES

```c
// 0x2203B2465619270D
void _SET_ENTITY_ONLY_DAMAGED_BY_ALLIES(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C14920",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_ONLY_DAMAGED_BY_ALLIES",
 "estimate_confidence": "low",
 "estimate_evidence": "Dynamic entity: sets/clears bit 11 of +0xec. Scripts set 1 on peds and a heli and its driver next to SET_ENTITY_NO_COLLISION_ENTITY, SET_ENTITY_ONLY_DAMAGED_BY_PLAYER. Noun is a guess."
}
```
