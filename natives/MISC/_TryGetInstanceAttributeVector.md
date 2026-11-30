---
ns: MISC
aliases: ["TUNABLE_GET_ARRAY_INT"]
confidence: rage.tools estimate low
---
## _TRY_GET_INSTANCE_ATTRIBUTE_VECTOR

```c
// 0x7C8D371B53AD0347
BOOL _TRY_GET_INSTANCE_ATTRIBUTE_VECTOR(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x04509830",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_INSTANCE_ATTRIBUTE_VECTOR",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 (+0x180): binary search by attribute key, then by 64-bit id (idHigh<<32|idLow), in the typed table at +0x68, 2-cell value; script Method_11 returns it or a 2-cell default. One of 7 typed twins; type suffix inferred from width and default, order kept."
}
```
