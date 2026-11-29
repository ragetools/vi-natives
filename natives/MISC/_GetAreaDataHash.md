---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_AREA_DATA_HASH

```c
// 0x81EB895A8F9063D0
BOOL _GET_AREA_DATA_HASH(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C192D0",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_AREA_DATA_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14186bb20(area, key, &out): extension 0x9b sorted key -> value map, value vfunc+8 isType(3) then *out = value+8; type-3 values are written by 0xAF19 (value vtable 0x146536bb0, isType accepts 3); HASH (vs INT for type 2) is a guess"
}
```
