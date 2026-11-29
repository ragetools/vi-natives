---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_INTERACTION_POINT_COORDS

```c
// 0x29903C7A0C637A32
BOOL _GET_INTERACTION_POINT_COORDS(Entity p0, int p1, Any* p2, Any* p3, Any* p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03C0AF60",
 "calls": 5,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_INTERACTION_POINT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, point hash, &vec, &vec, &bool) -> bool: archetype extension (vfunc +0x120, slot DAT_14a95df40) hash table of 0x50-byte entries keyed by hash; entry type byte +0x5c 8/9 computes a world position through 14003a520 (bool true), else copies local +0x40 and NaN; always called after 0x9076 with the same hash in a switch over 13 hashes; noun from the estimate"
}
```
