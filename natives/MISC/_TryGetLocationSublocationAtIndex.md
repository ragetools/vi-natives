---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_SUBLOCATION_AT_INDEX

```c
// 0xA879DC766CAD02DF
BOOL _TRY_GET_LOCATION_SUBLOCATION_AT_INDEX(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04509E30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_SUBLOCATION_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450dd20: same store entry; when index < count +0x44, out = qword (+0x48)[index]; scripts loop i < 0x5200(id) and build a child object from each element."
}
```
