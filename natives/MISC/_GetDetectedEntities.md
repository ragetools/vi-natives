---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DETECTED_ENTITIES

```c
// 0xAB0C12C0A0139DE5
int _GET_DETECTED_ENTITIES(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD1620",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_DETECTED_ENTITIES",
 "estimate_confidence": "low",
 "estimate_evidence": "143ce2c90: 143b2a530 walks table 0x1492e2900 of pool handles, filters each by 143b2a720 and collects them, 145a84e00 copies the list to the script array and returns the count. gamemodes calls it with p0.f_58 and a ref array."
}
```
