---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_OWNED_ENTITY

```c
// 0x1717D2008BA47666
Entity _GET_OWNED_ENTITY(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0BDE0",
 "calls": 160,
 "arg_cells": 4,
 "return_cells": 2,
 "estimate": "ENTITY::_GET_OWNED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: bracket tightens to GET_OFFSET_FROM_ENTITY_IN_WORLD_COORDS..GET_PED_INDEX_FROM_ENTITY_INDEX (144D in between); component FUN_144fc0920 +0x24/+0x28 -> FUN_144fc0990(slot & 0x7f, | 0x40); the other users of 144fc0990 carry no names; relation word unsettled"
}
```
