---
ns: OBJECT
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
 "estimate": "OBJECT::_SET_MAP_ENTITY_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: pointer to an entity handle -> 14133bbd0, checked against 144e8f440(144e3bfa0(ent), DAT_14aae388c), then 141cb3070(ent, int, bool); callers pass 1 mostly, near PIN_CLOSEST_MAP_ENTITY and _SET_ENTITY_FULLY_LOOTED; the bracket is not ordered"
}
```
