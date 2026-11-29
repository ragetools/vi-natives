---
ns: ENTITY
confidence: rage.tools estimate low
---
## _ADD_NON_TARGETABLE_ENTITY

```c
// 0x664F7B66A047DC8C
void _ADD_NON_TARGETABLE_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C04A10",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_ADD_NON_TARGETABLE_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity): 143c38850 appends the entity id to the list DAT_14a21b760+0x280b38 (count 14a49c294); 1455c2e50 tests membership and 14338c7e0 clears a target entry when the entity is listed; 0x108DEA55A83574A6 (shipped REMOVE_PARTICLE_FX_FROM_ENTITY, layout) is its remover 1439d6ba0, which that name does not describe; noun chosen so both sort"
}
```
