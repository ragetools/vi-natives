---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DISCOVERABLE_COORDS

```c
// 0x46672075B8E14E2E
Vector3 _GET_DISCOVERABLE_COORDS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1840",
 "calls": 37,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_DISCOVERABLE_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash) -> vector: FUN_143ce1e70(out, hash, 0) returns the record's position; results fed to GET_INTERIOR_AT_COORDS and offset by (0, 0, -50); same table and noun caveat as 0x52A8"
}
```
