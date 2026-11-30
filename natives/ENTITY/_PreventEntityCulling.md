---
ns: ENTITY
aliases: ["_PREVENT_ENTITY_FROM_BEING_LOOTED"]
confidence: rage.tools estimate low
---
## _PREVENT_ENTITY_CULLING

```c
// 0xFB52909D66F4178B
void _PREVENT_ENTITY_CULLING(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C0FDC0",
 "calls": 24,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_PREVENT_ENTITY_CULLING",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves the entity and adds (TRUE) or removes its pool handle in the hash set DAT_1478b0060/68; 22 of 24 calls pass 1, next to blocking flags and _REMOVE_ENTITY_FROM_ENTITY_MASK"
}
```
