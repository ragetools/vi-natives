---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_MAP_ENTITY_FLAG

```c
// 0xA63E7E095D355162
void _SET_MAP_ENTITY_FLAG(Any* p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04C17BD0",
 "calls": 24,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_MAP_ENTITY_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes a pointer to an entity handle, resolves the entity, checks it against a map-entity set (144e8f440) and calls 141cb3070(ent, hash, bool); scripts pass tagged props with hashes like 0x01D11246 before _SET_ENTITY_FULLY_LOOTED"
}
```
