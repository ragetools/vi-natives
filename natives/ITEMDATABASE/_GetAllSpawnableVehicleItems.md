---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_ALL_SPAWNABLE_VEHICLE_ITEMS

```c
// 0xFDD11D31045E5532
void _GET_ALL_SPAWNABLE_VEHICLE_ITEMS(Any* p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81B40",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ITEMDATABASE::_GET_ALL_SPAWNABLE_VEHICLE_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&int[] out, bool) void: 144ab5700 walks the definition list DAT_14a4b9c2c/c30 (the list wave 3's _BAKE_VEHICLE_SETUP_HASH reads) and fills a script array (heap check DAT_14abce178, at most 0x20); a story script iterates the result; must sort before 0x9069 (_GET_ALL_VEHICLE_MODEL_TAGS); the noun is a guess"
}
```
