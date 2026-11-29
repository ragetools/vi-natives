---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_MATCHING_ENTITIES_IN_SCRIPT_AREA

```c
// 0xF264E6DA6193AEFB
int _GET_MATCHING_ENTITIES_IN_SCRIPT_AREA(int p0, int p1, int p2, int p3, Any p4, Any p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03C0B8C0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_MATCHING_ENTITIES_IN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, itemset, int, int, i64, string) -> int via 141db0860: the 6-cell shape of GET_MATCHING_ENTITIES (volume, itemset, type, ..., string) with an int id first; the caller fills a new itemset then walks it; X_SUFFIX sorts directly before GET_MATCHING_ENTITIES; the area reading of argument 1 is unverified"
}
```
