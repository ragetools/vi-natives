---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_WEARING_ITEM_IN_CATEGORY

```c
// 0xEF6490AA6C162BBA
BOOL _IS_PED_WEARING_ITEM_IN_CATEGORY(Ped p0, int p1);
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
 "estimate_evidence": "(ped, hash): appearance component through 1402255d0 looks the hash up in the global set 0x1490972ac and tests the ped's worn items; scripts pick bandana/hat variants (base/Down/raised) by it"
}
```
