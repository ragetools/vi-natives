---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CURRENT_NUMBER_OF_TRACKED_SOURCES_ON_ENTITY

```c
// 0x4382DFD9B5266CA6
unsigned int _GET_CURRENT_NUMBER_OF_TRACKED_SOURCES_ON_ENTITY(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C09410",
 "calls": 8,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_GET_CURRENT_NUMBER_OF_TRACKED_SOURCES_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash, float) -> uint: 143c312c0 -> 1439ddb00 scans the same 0x290-byte records for ones attached to the entity (entity type +0x30 == 2 path, record kinds 4/6) matching the hash; keysbossplanedinner* read four hashes (0x3CA33F5E...) at once; entity twin of 5A1D"
}
```
