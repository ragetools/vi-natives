---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DETECTED_ENTITIES

```c
// 0xAB0C12C0A0139DE5
int _GET_DETECTED_ENTITIES(int p0, Any* p1);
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
 "estimate_evidence": "confidence:low: (id, &array) -> count: 143b2a530(id, list) collects handles from table 0x1492e2900/0x1492e1d48 and 145a84e00 copies them to the script array; one call site after 0xE9287C410F231E23; noun a guess"
}
```
