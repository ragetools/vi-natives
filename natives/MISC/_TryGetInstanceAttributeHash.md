---
ns: MISC
aliases: ["TRY_GET_PLAYER_DATA_INT"]
confidence: rage.tools estimate low
---
## _TRY_GET_INSTANCE_ATTRIBUTE_HASH

```c
// 0xBECF73D91A46571D
BOOL _TRY_GET_INSTANCE_ATTRIBUTE_HASH(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x04509770",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_INSTANCE_ATTRIBUTE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 (+0x180): binary search by attribute key, then by 64-bit id (idHigh<<32|idLow), in the typed table at +0x20, 4-byte value; script Method_6 falls back to (uint)default. One of 7 typed twins; type suffix inferred from width and default, order kept."
}
```
