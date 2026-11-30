---
ns: MISC
aliases: ["TRY_GET_PLAYER_DATA_FLOAT"]
confidence: rage.tools estimate low
---
## _TRY_GET_INSTANCE_ATTRIBUTE_FLOAT

```c
// 0x2082B2A2816D154D
BOOL _TRY_GET_INSTANCE_ATTRIBUTE_FLOAT(int p0, int p1, int p2, Vector3* p3);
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
 "rva": "0x045096B0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_INSTANCE_ATTRIBUTE_FLOAT",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 (+0x180): binary search by attribute key, then by 64-bit id (idHigh<<32|idLow), in the typed table at +0x38, 4-byte value; script Method_10 returns it or the default. One of 7 typed twins; type suffix inferred from width and default, order kept."
}
```
