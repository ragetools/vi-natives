---
ns: MISC
aliases: ["TUNABLE_TRY_GET_ENUM"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_TAG_BOOL

```c
// 0x6AB115D955C103DB
BOOL _TRY_GET_LOCATION_TAG_BOOL(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04509E90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_TAG_BOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450dcf0: second store (SharedBy20 accessor), binary search of 40-byte entries at +0x10/+0x18 by id, out = byte at entry+0x10; exposed as Method_8 of a typed-value wrapper class in shared."
}
```
