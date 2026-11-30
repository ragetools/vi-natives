---
ns: MAP
confidence: rage.tools estimate low
---
## _GET_RADAR_BLIPS_BY_CATEGORY

```c
// 0x85C1827BF34DD7A0
void _GET_RADAR_BLIPS_BY_CATEGORY(Any* p0, Any* p1, Any* p2, Any* p3, Any* p4, Any p5, Any p6, Any p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x044BF400",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "MAP::_GET_RADAR_BLIPS_BY_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f5130: manager DAT_149e24dc0, FUN_14226c9c0 for categories 0..6 and 12 fills eight lists, each copied into a script array; shared reads list0[0] under Hash(\"player\"). Manager identity is a guess."
}
```
