---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_PICKUP_HASH_ENABLED

```c
// 0x8E1A2837A38068D9
BOOL _GET_PICKUP_HASH_ENABLED(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C13AC0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_PICKUP_HASH_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, byte) -> bool: 144c1f1c0 -> 14293f770(DAT_14aae3828 map, hash, byte): entry found with +5 == byte; the setter is 0x3A5F (hash array + byte via 14293f820, estimate _SET_OBJECT_TYPES_ENABLED), which gamemodes calls with {hash},1 when this is false; between _GET_OFFSET_FROM_COORD_AND_ROTATION_IN_WORLD_COORDS and GET_PICKUP_OBJECT, so GET_PICKUP_[A-N]; noun a guess"
}
```
