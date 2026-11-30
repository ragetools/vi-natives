---
ns: MISC
aliases: ["TUNABLE_TRY_GET_STRING"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_VALUE_INT

```c
// 0x4120447EF3E09F9E
BOOL _TRY_GET_LOCATION_VALUE_INT(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0450A070",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_VALUE_INT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450db90: second store, binary search of 32-byte entries at +0x28 (count +0x30) by id, out = int at entry+8; Method_11 of the typed-value wrapper class."
}
```
