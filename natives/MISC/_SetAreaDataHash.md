---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_AREA_DATA_HASH

```c
// 0xAF1936091C11044F
BOOL _SET_AREA_DATA_HASH(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C1A550",
 "calls": 89,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_SET_AREA_DATA_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c1d280(area, key, value): 143c1d200 gets or creates the area's 0x9b key/value extension (vtable 0x146536a90) and inserts a value object of vtable 0x146536bb0 whose isType accepts 3, the type 0x81EB reads; 75 calls (area, 0xC280B494, Method_74(...)); value kind guessed"
}
```
