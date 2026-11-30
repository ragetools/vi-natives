---
ns: MISC
aliases: ["_TRY_GET_LOCATION_VECTOR"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_VALUE_SUBENTRY_AT_INDEX

```c
// 0x1F92EB6E86D71533
BOOL _TRY_GET_LOCATION_VALUE_SUBENTRY_AT_INDEX(int p0, int p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x0450A190",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_VALUE_SUBENTRY_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450daa0: FUN_142b325d0(second store, id, key) finds a sub-record, out = first int of element index (0x18 stride) when in range; shared loops i < 0x9615(p1,p2) next to 0x7BD2."
}
```
