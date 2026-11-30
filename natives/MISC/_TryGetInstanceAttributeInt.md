---
ns: MISC
aliases: ["TRY_GET_PLAYER_DATA_STRING"]
confidence: rage.tools estimate low
---
## _TRY_GET_INSTANCE_ATTRIBUTE_INT

```c
// 0xEDA1A08A5A88D791
BOOL _TRY_GET_INSTANCE_ATTRIBUTE_INT(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x045097D0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_INSTANCE_ATTRIBUTE_INT",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 (+0x180): binary search by attribute key, then by 64-bit id (idHigh<<32|idLow), in the typed table at +0x08, 4-byte value; script Method_4 returns it or the default. One of 7 typed twins; type suffix inferred from width and default, order kept."
}
```
