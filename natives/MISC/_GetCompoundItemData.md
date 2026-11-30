---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_COMPOUND_ITEM_DATA

```c
// 0x204BCBA2DC0FB235
Entity _GET_COMPOUND_ITEM_DATA(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C090D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "MISC::_GET_COMPOUND_ITEM_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "143c31440: record via the lookup _GET_COMPOUND_NUM_COMPLETED_TASKS uses; scans 24-byte entries at +0xd0 (count +0xd8) for key and returns its sub-array (ptr +8, count +0x10, elem size 8). One shared.cs caller copies the array into a struct list."
}
```
