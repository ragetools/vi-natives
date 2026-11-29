---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_WEARING_ITEM_IN_CATEGORY

```c
// 0xEF6490AA6C162BBA
BOOL _IS_PED_WEARING_ITEM_IN_CATEGORY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8C160",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_WEARING_ITEM_IN_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash) -> bool: appearance component 7 (1450a16e0) through 1402255d0, which looks the hash up in a global set (0x1490972ac) and tests the worn items of the ped; the next named handler is _IS_PED_WEARING_ITEM_WITH_TAG; scripts pass 0x00636E10 (unresolved) for player and perschar peds"
}
```
