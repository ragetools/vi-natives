---
ns: ENTITY
confidence: rage.tools estimate low
---
## _WAS_ENTITY_LINKED_TO_ENTITY

```c
// 0xD02B687D871EB9E6
BOOL _WAS_ENTITY_LINKED_TO_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C184E0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ENTITY::_WAS_ENTITY_LINKED_TO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity A, entity B) -> 143c21740: component 144fc0920 of A (by +0x9c) holds a list (+0x14 count, +0x18 array) that contains B (1403d1eb0); the script returns early when true; bracket USE_PARTICLE_FX_ASSET < x < WASH_DECALS_FROM_VEHICLE"
}
```
