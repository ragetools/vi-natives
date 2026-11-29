---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _ROPE_GET_ENTITY_ROPES

```c
// 0x772D41C89A888352
BOOL _ROPE_GET_ENTITY_ROPES(Entity p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044617C0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PHYSICS::_ROPE_GET_ENTITY_ROPES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash, &array) -> bool: entity rope manager (144480080(entity, 0)), 14447fc70 counts the live ropes of that hash (+0x28 == -1, +8 set) in 0x110-byte groups and fills the array; script returns 0 when the array is empty; entity twin of 0xDD43"
}
```
