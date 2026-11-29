---
ns: ITEMSETS
confidence: rage.tools estimate low
---
## _GET_KNOWN_PEDS_IN_RADIUS

```c
// 0x8B9AAE89F3C6D24C
void _GET_KNOWN_PEDS_IN_RADIUS(Vector3 p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E86580",
 "calls": 102,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ITEMSETS::_GET_KNOWN_PEDS_IN_RADIUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: spatial query 0x1453e2820 on 0x14ab72e08 (type masks 0xc0/0x80), up to 32 entities into the itemset; bracket GET_KEY_FOR_ENTITY_IN_ROOM..GET_LENGTH_OF_LITERAL_STRING forces the odd word; which entities the masks select is not identified"
}
```
